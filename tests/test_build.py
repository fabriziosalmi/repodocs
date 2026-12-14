"""Run with: python3 -I tests/test_build.py"""
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.error
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import build as B  # noqa: E402

TOKEN = "gh" + "p_" + "A1b2" * 9
LONG = "\n\n".join(f"## Part {i}\n\n" + f"Sentence {i} è lunga. " * 30 + "\n\n```sh\nrun\n```" for i in range(60))
KEY = "-----BEGIN RSA PRIVATE " + "KEY-----"


def repo(name, **changes):
    r = {
        "name": name,
        "full_name": f"{B.OWNER}/{name}",
        "owner": {"login": B.OWNER},
        "private": False,
        "visibility": "public",
        "fork": False,
        "archived": False,
        "disabled": False,
        "default_branch": "main",
        "description": f"What {name} does",
        "homepage": "",
        "language": "Go",
        "license": {"spdx_id": "MIT"},
        "topics": ["one", "two"],
    }
    r.update(changes)
    return r


def server(repos, readmes, calls=None):
    def get(url, token=None):
        if calls is not None:
            calls.append((url, token))
        if url.startswith("https://api.github.com/"):
            page = int(url.rsplit("=", 1)[1])
            return json.dumps(repos[(page - 1) * 100 : page * 100]).encode()
        name, file = url.split("/")[4], url.rsplit("/", 1)[1]
        text = readmes.get(name)
        return text.encode() if text is not None and file == "README.md" else None

    return get


def body(text, name="app"):
    return "\n\n".join(b for _, b in B.clean(text, repo(name)))


class Selection(unittest.TestCase):
    def names(self, *repos):
        return [r["name"] for r in B.select(list(repos))]

    def test_forks_archived_disabled_and_itself_are_left_out(self):
        others = [repo("f", fork=True), repo("x", archived=True), repo("d", disabled=True), repo(B.SELF)]
        self.assertEqual(self.names(repo("b"), repo("a"), *others), ["a", "b"])

    def test_one_private_repository_stops_everything(self):
        hidden = "secret-name"
        for bad in (repo(hidden, private=True), repo(hidden, visibility="private"), repo(hidden, visibility=None)):
            with self.assertRaises(B.BuildError) as e:
                self.names(repo("a"), bad)
            self.assertNotIn(hidden, str(e.exception), "the log of a public workflow must not name it")

    def test_a_missing_answer_is_not_a_no(self):
        for field in ("private", "fork", "archived", "disabled"):
            for value in (None, "false", 0):
                with self.assertRaises(B.BuildError):
                    self.names(repo("a", **{field: value}))

    def test_names_and_owner(self):
        other_owner = repo("a", owner={"login": "other"})
        for bad in (repo(".."), repo("a/b"), repo(""), other_owner, repo("a", full_name="other/a")):
            with self.assertRaises(B.BuildError):
                self.names(bad)
        with self.assertRaises(B.BuildError):
            self.names(repo("App"), repo("app"))

    def test_every_page_is_read(self):
        repos = [repo(f"r{i:03}") for i in range(205)]
        self.assertEqual(len(B.list_repos(server(repos, {}))), 205)


class Download(unittest.TestCase):
    def test_the_token_goes_to_the_list_only(self):
        calls = []
        B.build(server([repo("a"), repo("b")], {"a": "text a"}, calls), token="T")
        for url, token in calls:
            self.assertEqual(token, "T" if url.startswith("https://api.github.com/users/") else None, url)
        self.assertTrue(any("raw.githubusercontent.com" in u for u, _ in calls))

    def test_an_error_is_not_a_missing_readme(self):
        for code, missing in ((403, False), (429, False), (500, False), (404, True)):
            error = urllib.error.HTTPError("u", code, "", {}, None)
            with mock.patch("urllib.request.urlopen", side_effect=error), mock.patch("time.sleep"):
                if missing:
                    self.assertIsNone(B.fetch("https://raw.githubusercontent.com/x"))
                else:
                    self.assertRaises(B.BuildError, B.fetch, "https://raw.githubusercontent.com/x")

    def test_a_readme_has_a_limit(self):
        with mock.patch("urllib.request.urlopen", return_value=io.BytesIO(b"x" * (B.MAX_README + 1))):
            self.assertRaises(B.BuildError, B.fetch, "https://raw.githubusercontent.com/x")

    def test_a_repository_without_readme_keeps_its_description(self):
        files = B.build(server([repo("a")], {}))
        self.assertIn("What a does", files["a/a-128.md"])


class Cleaning(unittest.TestCase):
    def test_badges_images_and_html_go_and_text_stays(self):
        text = body(
            '<div align="center">\n<img src="logo.png"\n width="10">\n\n**Bold** <br> next\n</div>\n\n'
            "[![CI](https://img.shields.io/a)](https://ci) ![b][c] | [![x][y]][z]\n\n<!-- hidden\n\nnote -->\n\nEnd"
        )
        self.assertEqual(text.split(), ["**Bold**", "next", "End"])

    def test_code_is_not_changed(self):
        code = '```html\n<div><img src="a"></div> ![x](y) <!-- c --> [a](b)\n\n\n&amp;\n```'
        self.assertEqual(body("Text\n\n" + code), "Text\n\n" + code)
        self.assertEqual(body("Use `<div>` and `![a](b)` here"), "Use `<div>` and `![a](b)` here")

    def test_placeholders_are_not_html(self):
        self.assertEqual(body("run app <name> <file>"), "run app <name> <file>")

    def test_links_become_absolute(self):
        base = f"https://github.com/{B.OWNER}/app/blob/main"
        for given, expected in {
            "[a](docs/x.md)": f"[a]({base}/docs/x.md)",
            "[a](./x.md#y)": f"[a]({base}/x.md#y)",
            "[a](/x.md)": f"[a]({base}/x.md)",
            "[a](https://e.org/x_(y))": "[a](https://e.org/x_(y))",
            "[a](#part)": "a",
            "[a](mailto:me@example.com)": "a",
            "[a](javascript:x)": "a",
            '<a href="x.md">see <b>it</b></a>': f"[see **it**]({base}/x.md)",
        }.items():
            self.assertEqual(body(given), expected)

    def test_indented_html_text_is_not_code(self):
        self.assertEqual(body("<p>\n    See\n    [a](https://e.org)\n</p>").strip(), "See\n[a](https://e.org)")

    def test_a_title_without_text_goes(self):
        self.assertEqual(body("# App\n\n## Badges\n\n![a](b)\n\n## Use\n\nText\n\n## End"), "## Use\n\nText")

    def test_a_fence_that_never_closes_is_closed(self):
        self.assertEqual(body("```sh\nls"), "```sh\nls\n```")

    def test_invisible_characters_go(self):
        for a, b in B.INVISIBLE_RANGES:
            for code in {a, b} - {13}:
                self.assertEqual(body("one" + chr(code) + "two"), "onetwo", hex(code))
                self.assertEqual(body("```\none" + chr(code) + "two\n```"), "```\nonetwo\n```", hex(code))

    def test_tokens_and_addresses_go(self):
        for text in (f"key {TOKEN}", f"`{TOKEN}`", f"```\n{TOKEN}\n```"):
            self.assertNotIn(TOKEN, body(text))
            self.assertIn("<token>", body(text))
        self.assertEqual(body("write to me@real.org."), "write to <email>.")
        for kept in ("admin@example.com", "git@github.com:a/b.git", "app@1.2.3", "tool@v1.0"):
            self.assertEqual(body(kept), kept)


class Budgets(unittest.TestCase):
    def test_no_document_is_over_its_budget_or_broken(self):
        files = B.build(server([repo("a")], {"a": LONG}))
        previous = 0
        for b in B.BUDGETS:
            doc = files[f"a/a-{b}.md"]
            n = len(doc.encode())
            self.assertLessEqual(n, b * B.BYTES_PER_TOKEN)
            self.assertGreater(n, previous)
            self.assertEqual(doc.count("```") % 2, 0)
            self.assertTrue(doc.endswith(B.NOTE))
            self.assertNotRegex(doc[: -len(B.NOTE)], r"\n#+ [^\n]*\n*\Z")
            previous = n

    def test_the_index_says_what_is_complete(self):
        files = B.build(server([repo("a")], {"a": "Short text."}))
        for d in json.loads(files["index.json"])["repositories"][0]["documents"].values():
            self.assertTrue(d["complete"])
            self.assertNotIn(B.NOTE, files[d["path"]])

    def test_a_start_that_does_not_fit_gives_way_to_text(self):
        blocks = B.clean("```\n" + "x\n" * 900 + "```\n\nThe text.", repo("a"))
        self.assertIn("The text.", B.render(repo("a"), blocks, 128)[0])

    def test_a_link_is_not_cut_in_half(self):
        text = "word " * 12 + "[a label of words](https://example.com/" + "a" * 60 + ") more"
        for limit in range(62, 150):
            self.assertNotRegex(B.shorten(text, limit), r"\[[^\]]*\Z|\]\([^)]*\Z")


class Writing(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.out = os.path.join(self.dir.name, "docs")
        self.addCleanup(self.dir.cleanup)

    def put(self, *names, **options):
        files = B.build(server([repo(n) for n in names], {n: "Text." for n in names}))
        return B.write(files, self.out, **options)

    def test_a_removed_repository_leaves_nothing(self):
        self.put(*"abcdefghij")
        self.assertEqual(self.put(*"abcdefghi"), ([], ["j"]))
        self.assertFalse(os.path.exists(os.path.join(self.out, "j")))
        self.assertEqual(os.listdir(self.dir.name), ["docs"])

    def test_a_list_that_shrinks_too_much_is_refused(self):
        self.put(*"abcdefghij")
        self.assertRaises(B.BuildError, self.put, *"abcdefg")
        self.assertTrue(os.path.exists(os.path.join(self.out, "j")))
        self.put(*"abcdefg", allow_shrink=True)
        self.assertFalse(os.path.exists(os.path.join(self.out, "j")))

    def test_an_empty_list_is_refused(self):
        self.assertRaises(B.BuildError, self.put, allow_shrink=True)

    def test_verify_sees_changed_extra_and_missing_files(self):
        path = os.path.join(self.out, "a", "a-128.md")
        self.put("a", "b")
        self.assertEqual(B.verify(self.out), 2)
        with open(path, "a") as f:
            f.write("x")
        self.assertRaises(B.BuildError, B.verify, self.out)
        self.put("a", "b")
        os.mkdir(os.path.join(self.out, "private"))
        with open(os.path.join(self.out, "private", "private-128.md"), "w"):
            pass
        self.assertRaises(B.BuildError, B.verify, self.out)
        self.put("a", "b")
        os.remove(path)
        self.assertRaises((B.BuildError, FileNotFoundError), B.verify, self.out)

    def test_the_last_check_stops_what_cleaning_missed(self):
        for text in (TOKEN, KEY, "me@real.org", chr(0x202E)):
            self.assertRaises(B.BuildError, B.check_text, "x", "a " + text + " b")
        self.assertRaises(B.BuildError, B.build, server([repo("a")], {"a": f"```\n{KEY}\n```"}))

    def test_the_page_escapes_descriptions(self):
        files = B.build(server([repo("a", description="<script>x</script>")], {}))
        self.assertNotIn("<script>", files["index.html"])


if __name__ == "__main__":
    unittest.main()
