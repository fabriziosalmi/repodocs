#!/usr/bin/env python3
"""Build short documents, one per public repository, for AI assistants.

The list comes from the public GitHub API and every README is downloaded without
credentials, so a private repository cannot be read. Forks, archived and disabled
repositories are left out. Nothing is written until every check has passed.
"""
import argparse
import hashlib
import html
import json
import os
import re
import shutil
import sys
import tempfile
import textwrap
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

OWNER = "fabriziosalmi"
SELF = "repodocs"
PAGES = f"https://{OWNER}.github.io/{SELF}"
IDENTITY = f"https://{OWNER}.github.io/identity/llms.txt"
BUDGETS = (128, 256, 512, 1024, 2048, 4096, 8192)
BYTES_PER_TOKEN = 4  # an approximation: no tokenizer is used
MAX_README = 1 << 20
README_NAMES = ("README.md", "readme.md", "Readme.md", "README.rst", "README.txt", "README")
MIN_KEPT = 0.8  # a list that loses more than a fifth of the repositories is not believed
NAME = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*\Z")


class BuildError(Exception):
    pass


# --- reading ---------------------------------------------------------------


def fetch(url, token=None, tries=3):
    """Return the body, or None when the address does not exist."""
    headers = {"User-Agent": SELF}
    if token:
        headers["Authorization"] = "Bearer " + token
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
                body = r.read(MAX_README + 1)
            if len(body) > MAX_README:
                raise BuildError(f"{url}: larger than {MAX_README} bytes")
            return body
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if attempt == tries - 1 or e.code in (401, 403, 429):
                raise BuildError(f"{url}: HTTP {e.code}") from e
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt == tries - 1:
                raise BuildError(f"{url}: {e}") from e
        time.sleep(2**attempt)


def select(repos):
    """Keep public sources only. One private repository in the list stops the build."""
    kept, seen = [], set()
    for r in repos:
        name = r["name"]
        for field in ("private", "fork", "archived", "disabled"):
            if not isinstance(r.get(field), bool):
                raise BuildError(f"{name}: the list does not say whether it is {field}")
        if r["private"] or r.get("visibility") != "public":
            raise BuildError("the list contains a repository that is not public: stopped")
        if r["owner"]["login"] != OWNER or r["full_name"] != f"{OWNER}/{name}":
            raise BuildError(f"{name}: unexpected owner")
        if not NAME.match(name) or name.lower() in seen:
            raise BuildError(f"unusable repository name {name!r}")
        seen.add(name.lower())
        if not (r["fork"] or r["archived"] or r["disabled"] or name == SELF):
            kept.append(r)
    return sorted(kept, key=lambda r: r["name"].lower())


def list_repos(get, token=None):
    repos, page = [], 1
    while True:
        body = get(f"https://api.github.com/users/{OWNER}/repos?type=owner&sort=full_name&per_page=100&page={page}", token)
        if body is None:
            raise BuildError("the list of repositories was not found")
        part = json.loads(body)
        if not isinstance(part, list):
            raise BuildError("the list of repositories is not a list")
        repos += part
        if len(part) < 100:
            return repos
        page += 1


def readme(repo, get):
    """Download the README as anybody could: no credential is ever sent here."""
    branch = urllib.parse.quote(repo["default_branch"], safe="/")
    for name in README_NAMES:
        body = get(f"https://raw.githubusercontent.com/{OWNER}/{repo['name']}/{branch}/{name}")
        if body is not None:
            return name, body.decode("utf-8", "replace")
    return None, ""


# --- cleaning --------------------------------------------------------------

TAGS = (
    "a abbr align article aside b big blockquote br caption center code col colgroup dd del details div dl dt em "
    "figcaption figure font footer h1 h2 h3 h4 h5 h6 header hr i iframe img input ins kbd li main mark nav ol p "
    "picture pre q s samp section small source span strike strong sub summary sup svg path table tbody td tfoot "
    "th thead time tr tt u ul video"
).split()
TAG = re.compile(r"</?(?:%s)(?:\s[^<>]*)?/?>" % "|".join(TAGS), re.I)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
# Control, zero-width, bidirectional and tag characters, by code point.
INVISIBLE_RANGES = (
    (0x00, 0x08), (0x0B, 0x1F), (0x7F, 0x9F), (0xAD, 0xAD), (0x200B, 0x200F),
    (0x2028, 0x202E), (0x2060, 0x206F), (0xFEFF, 0xFEFF), (0xE0000, 0xE007F),
)  # fmt: skip
INVISIBLE = re.compile("[" + "".join(f"{chr(a)}-{chr(b)}" for a, b in INVISIBLE_RANGES) + "]")
SECRETS = re.compile(
    r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|glpat-[\w-]{15,}|AKIA[0-9A-Z]{16}|\bsk-[\w-]{16,}"
    r"|AIza[\w-]{30,}|xox[abprs]-[\w-]{10,}|eyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]+"
)
PRIVATE_KEY = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")
EMAIL = re.compile(r"(?<![\w.+/-])(?!git@)[\w.+-]+@(?:[\w-]+\.)+[A-Za-z]{2,}(?![\w@])")
EXAMPLE = re.compile(r"@(?:[\w-]+\.)*(?:example(?:\.\w+)?|test|invalid|localhost|local)$", re.I)
HIDDEN, GONE = chr(0), chr(1)  # marks used while cleaning: INVISIBLE removed them from the input


def segments(text):
    """Split into (is_code, text): fenced blocks are never changed."""
    out, buf, fence = [], [], None
    for line in text.split("\n"):
        m = FENCE.match(line)
        if fence is None and m and not (m[1][0] == "`" and "`" in m[2]):
            out.append((False, "\n".join(buf)))
            buf, fence = [line], m[1]
        elif fence and m and m[1][0] == fence[0] and len(m[1]) >= len(fence) and not m[2].strip():
            out.append((True, "\n".join(buf + [line])))
            buf, fence = [], None
        else:
            buf.append(line)
    if fence:
        buf.append(fence)
    out.append((bool(fence), "\n".join(buf)))
    return [s for s in out if s[1].strip()]


PARENS = r"\([^()]*(?:\([^()]*\)[^()]*)*\)"
IMAGE = r"!\[[^\]]*\](?:%s|\[[^\]]*\])" % PARENS


def prose(text, base):
    """Drop badges, images and HTML; make relative links absolute."""
    spans = []

    def hide(m):
        spans.append(m[0])
        return f"{HIDDEN}{len(spans) - 1}{HIDDEN}"

    both = re.S | re.I
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.S)
    text = re.sub(r"(?<!`)(`+)(?!`)(?:(?!\n\s*\n).)+?(?<!`)\1(?!`)", hide, text, flags=re.S)
    text = re.sub(r"\[\s*(?:%s\s*)+\](?:%s|\[[^\]]*\])" % (IMAGE, PARENS), GONE, text)
    text = re.sub(IMAGE, GONE, text)
    text = re.sub(r"<(svg|video|iframe|picture)\b.*?</\1\s*>", GONE, text, flags=both)
    text = re.sub(r"<(?:img|source|input)\b[^>]*>", GONE, text, flags=re.I)
    text = re.sub(r"""<a\b[^>]*?\bhref\s*=\s*["']([^"']*)["'][^>]*>\s*(.*?)\s*</a\s*>""", r"[\2](\1)", text, flags=both)
    text = re.sub(
        r"<h([1-6])\b[^>]*>\s*(.*?)\s*</h\1\s*>",
        lambda m: "\n\n" + "#" * int(m[1]) + " " + " ".join(m[2].split()) + "\n\n",
        text,
        flags=both,
    )
    text = re.sub(r"<(b|strong)>\s*(.*?)\s*</\1>", r"**\2**", text, flags=both)
    text = re.sub(r"<summary\b[^>]*>\s*(.*?)\s*</summary\s*>", r"\n\n\1\n\n", text, flags=both)
    text = re.sub(r"<li\b[^>]*>", "\n- ", text, flags=re.I)
    text = re.sub(
        r"</?(?:p|div|center|tr|table|ul|ol|details|section|header|footer|blockquote)\b[^<>]*>|<br\s*/?>",
        "\n",
        text,
        flags=re.I,
    )
    text = re.sub(r"</t[dh]\s*>", " ", text, flags=re.I)
    text = html.unescape(TAG.sub("", text))

    def link(m):
        label, url = m[1], m[2].strip()
        if not label.replace(GONE, "").strip():
            return GONE
        target = url.split(" ")[0].strip("<>")
        if target.startswith("#") or not target:
            return label
        if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
            return f"[{label}]({target})" if target.lower().startswith(("http:", "https:")) else label
        if target.startswith("//"):
            return f"[{label}](https:{target})"
        return f"[{label}]({base}/{re.sub(r'^(?:[.]?/)+', '', target)})"

    text = re.sub(r"\[([^\[\]]*)\]\(([^()]*(?:\([^()]*\)[^()]*)*)\)", link, text)
    lines = []
    for line in text.split("\n"):
        rest = line.replace(GONE, "")
        if rest != line and not re.search(r"\w", rest.replace(HIDDEN, "x")):
            continue  # only badges or images were here
        lines.append(rest.rstrip())
    return re.sub(f"{HIDDEN}(\\d+){HIDDEN}", lambda m: spans[int(m[1])], "\n".join(lines))


def redact(text):
    text = SECRETS.sub("<token>", text)
    return EMAIL.sub(lambda m: m[0] if EXAMPLE.search(m[0]) else "<email>", text)


def plain(text):
    return re.sub(r"[\W_]+", "", text).lower()


def clean(text, repo):
    """Return the README as a list of (is_code, block)."""
    base = f"https://github.com/{OWNER}/{repo['name']}/blob/{repo['default_branch']}"
    text = INVISIBLE.sub("", text.replace("\r\n", "\n").replace("\r", "\n"))
    if text.startswith("---\n") and "\n---\n" in text[4:2000]:
        text = text[text.index("\n---\n", 4) + 5 :]
    blocks = []
    for code, part in segments(text):
        if code:
            blocks.append((True, redact(part)))
            continue
        for block in re.split(r"\n\s*\n", prose(part, base)):
            block = INVISIBLE.sub("", redact(block.strip("\n")))
            if "](" in block:  # prose indented inside HTML, not an indented code block
                block = textwrap.dedent(block)
            if re.search(r"\w", block):
                blocks.append((False, block))
    if blocks and re.match(r"#\s", blocks[0][1]):
        title, _, after = blocks[0][1].partition("\n")
        if plain(title) == plain(repo["name"]):  # the document already starts with the name
            blocks[0:1] = [(False, after.strip("\n"))] if after.strip() else []
    return drop_empty_sections(blocks)


def level(block):
    m = None if block[0] else re.match(r"(#{1,6})\s[^\n]*\Z", block[1])
    return len(m[1]) if m else 0


def drop_empty_sections(blocks):
    """Remove a title with nothing under it, as a row of badges leaves behind."""
    out = []
    for b in blocks + [None]:
        n = level(b) if b else 1
        while out and n and level(out[-1]) >= n:
            out.pop()
        if b:
            out.append(b)
    return out


# --- writing ---------------------------------------------------------------


def size(text):
    return len(text.encode())


def shorten(text, limit):
    """Cut at a sentence, or at a word, so that the result is within limit bytes."""
    if size(text) <= limit:
        return text
    cut = text.encode()[: max(limit, 0)].decode("utf-8", "ignore")
    stops = [m.end() for m in re.finditer(r"[.!?](?=\s)", cut)]
    if stops and stops[-1] >= len(cut) // 2:
        return cut[: stops[-1]].rstrip()
    cut = cut[: cut.rfind(" ")] if " " in cut else ""
    if cut.count("[") > cut.count("](") or re.search(r"\]\([^)]*$", cut):
        cut = cut[: cut.rfind("[")]  # do not leave half a link
    return cut.rstrip(" ,;:([*_")


def header(repo, budget):
    out = f"# {repo['name']}\n\n"
    if repo["description"]:
        out += redact(INVISIBLE.sub("", " ".join(repo["description"].split()))) + "\n\n"
    facts = [f"Source: https://github.com/{OWNER}/{repo['name']}"]
    if budget >= 256:
        if repo.get("homepage"):
            facts.append(f"Site: {repo['homepage']}")
        if repo.get("language"):
            facts.append(f"Language: {repo['language']}")
        spdx = (repo.get("license") or {}).get("spdx_id")
        if spdx and spdx != "NOASSERTION":
            facts.append(f"License: {spdx}")
        if repo.get("topics"):
            facts.append("Topics: " + ", ".join(repo["topics"]))
    return out + "".join(f"- {f}\n" for f in facts)


NOTE = "\n[Cut here. The rest is in the README at the source.]\n"


def render(repo, blocks, budget):
    """Return (text, complete). The text never exceeds the budget."""
    limit = budget * BYTES_PER_TOKEN
    head = header(repo, budget)
    whole = head + "".join("\n" + text + "\n" for _, text in blocks)
    if size(whole) <= limit:
        return whole, True
    room = limit - size(head) - size(NOTE)
    if room < 0:
        raise BuildError(f"{repo['name']}: the description does not fit in {budget} tokens")
    kept = []
    for b in blocks:
        need = size(b[1]) + 2
        if need <= room:
            kept.append(b)
            room -= need
            continue
        if not b[0] and not level(b) and not re.search(r"^\s*\|", b[1], re.M):
            part = shorten(b[1], room - 2)
            if size(part) >= 60:
                kept.append((False, part))
                break
        if any(not level(k) for k in kept):
            break  # nothing is skipped in the middle; only a start that does not fit
        kept.clear()
    while kept and level(kept[-1]):
        kept.pop()
    return head + "".join("\n" + text + "\n" for _, text in kept) + NOTE, False


def check_text(name, text):
    email = next((m for m in EMAIL.finditer(text) if not EXAMPLE.search(m[0])), None)
    for what, found in (
        ("a token", SECRETS.search(text)),
        ("a private key", PRIVATE_KEY.search(text)),
        ("an invisible character", INVISIBLE.search(text)),
        ("an email address", email),
    ):
        if found:
            raise BuildError(f"{name}: the output contains {what}: stopped")


def build(get=fetch, token=None):
    """Return {path: text} for the whole site."""
    repos = select(list_repos(get, token))
    with ThreadPoolExecutor(8) as pool:
        readmes = list(pool.map(lambda r: readme(r, get), repos))
    files, index = {}, []
    for repo, (readme_name, text) in zip(repos, readmes):
        name = repo["name"]
        blocks = clean(text, repo)
        documents = {}
        for budget in BUDGETS:
            path = f"{name}/{name}-{budget}.md"
            doc, complete = render(repo, blocks, budget)
            if size(doc) > budget * BYTES_PER_TOKEN:
                raise BuildError(f"{path}: over its budget")
            files[path] = doc
            documents[str(budget)] = {
                "path": path,
                "bytes": size(doc),
                "complete": complete,
                "sha256": hashlib.sha256(doc.encode()).hexdigest(),
            }
        index.append(
            {
                "name": name,
                "description": redact(" ".join((repo["description"] or "").split())),
                "url": f"https://github.com/{OWNER}/{name}",
                "language": repo.get("language"),
                "topics": repo.get("topics") or [],
                "readme": readme_name,
                "documents": documents,
            }
        )
    top = {"schema_version": 1, "owner": OWNER, "identity": IDENTITY, "repositories": index}
    files["index.json"] = json.dumps(top, indent=1, ensure_ascii=False) + "\n"
    files["llms.txt"] = llms(index)
    files["index.html"] = page(index)
    for path, text in files.items():
        check_text(path, text)
    return files


def llms(index):
    out = f"""# {OWNER}: public repositories

> One short document per public repository, made from its README, in seven sizes.

- Who maintains them: {IDENTITY}
- Address of a document: {PAGES}/<name>/<name>-<size>.md
- Sizes, in tokens (about {BYTES_PER_TOKEN} bytes each): {", ".join(map(str, BUDGETS))}
- Machine-readable list, with the size and SHA-256 of every document: {PAGES}/index.json

The documents are a copy for quick reading. The repository is the source.

## Repositories

"""
    for r in index:
        text = f": {r['description']}" if r["description"] else ""
        out += f"- [{r['name']}]({PAGES}/{r['name']}/{r['name']}-512.md){text}\n"
    return out


def page(index):
    def item(r):
        name = html.escape(r["name"])
        return f'<li><a href="{name}/{name}-8192.md">{name}</a> {html.escape(r["description"])}</li>'

    style = (
        ":root{color-scheme:light dark}"
        "body{font:16px/1.5 system-ui,sans-serif;max-width:46rem;margin:2rem auto;padding:0 1rem}"
        "li{margin:.4rem 0;overflow-wrap:anywhere}"
    )
    rows = "\n".join(map(item, index))
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>repodocs</title>
<style>{style}</style>
<h1>repodocs</h1>
<p>One short document per public repository of <a href="https://github.com/{OWNER}">{OWNER}</a>, for AI assistants.
Start from <a href="llms.txt">llms.txt</a> or <a href="index.json">index.json</a>.
Source: <a href="https://github.com/{OWNER}/{SELF}">{OWNER}/{SELF}</a>.</p>
<ul>
{rows}
</ul>
</html>
"""


def published(out):
    try:
        with open(os.path.join(out, "index.json"), encoding="utf-8") as f:
            return {r["name"] for r in json.load(f)["repositories"]}
    except FileNotFoundError:
        return set()


def write(files, out, allow_shrink=False):
    """Replace the whole directory, so that nothing of a removed repository stays."""
    old = published(out)
    new = {r["name"] for r in json.loads(files["index.json"])["repositories"]}
    if not new:
        raise BuildError("no repository left: stopped")
    if len(new & old) < MIN_KEPT * len(old) and not allow_shrink:
        raise BuildError(
            f"{len(old - new)} of {len(old)} repositories would disappear: run with --allow-shrink if this is right"
        )
    tmp = tempfile.mkdtemp(prefix=".docs-", dir=os.path.dirname(os.path.abspath(out)))
    try:
        for path, text in {**files, ".nojekyll": ""}.items():
            target = os.path.join(tmp, path)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        os.chmod(tmp, 0o755)
        if os.path.exists(out):
            shutil.rmtree(out)
        os.rename(tmp, out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return sorted(new - old), sorted(old - new)


def verify(out):
    """Check that the directory holds exactly what its index lists."""
    with open(os.path.join(out, "index.json"), encoding="utf-8") as f:
        index = json.load(f)["repositories"]
    expected = {"index.json", "llms.txt", "index.html", ".nojekyll"}
    for r in index:
        for budget, d in r["documents"].items():
            expected.add(d["path"])
            with open(os.path.join(out, d["path"]), "rb") as f:
                body = f.read()
            if hashlib.sha256(body).hexdigest() != d["sha256"] or len(body) > int(budget) * BYTES_PER_TOKEN:
                raise BuildError(f"{d['path']}: not the document that index.json describes")
            check_text(d["path"], body.decode())
    found = {os.path.relpath(os.path.join(d, n), out) for d, _, names in os.walk(out) for n in names}
    if found != expected:
        raise BuildError(f"files that the index does not match: {sorted(found ^ expected)[:5]}")
    return len(index)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", default=os.path.join(here, "docs"))
    p.add_argument(
        "--allow-shrink", action="store_true", help="accept a list that lost more than a fifth of the repositories"
    )
    p.add_argument("--verify", action="store_true", help="only check the directory against its index; no network")
    a = p.parse_args()
    if a.verify:
        print(f"repositories: {verify(a.out)}, every document matches the index")
        return
    # The token only raises the rate limit of the public list. It is never sent for a README.
    files = build(token=os.environ.get("GITHUB_TOKEN"))
    added, removed = write(files, a.out, a.allow_shrink)
    verify(a.out)
    count = len(json.loads(files["index.json"])["repositories"])
    print(f"repositories: {count}, files: {len(files)}, added: {added}, removed: {removed}")


if __name__ == "__main__":
    try:
        main()
    except (BuildError, FileNotFoundError) as e:
        sys.exit(f"repodocs: {e}")
