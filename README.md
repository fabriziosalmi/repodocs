# repodocs

One short document per public repository of [fabriziosalmi](https://github.com/fabriziosalmi), made from its README, for AI assistants that need to know what a project is without reading all of it.

## Use it

Start from [llms.txt](https://fabriziosalmi.github.io/repodocs/llms.txt), which lists every repository with one line about it. Then read the size that fits:

```
https://fabriziosalmi.github.io/repodocs/<name>/<name>-<size>.md
```

`<size>` is 128, 256, 512, 1024, 2048, 4096 or 8192 tokens. A token is counted as 4 bytes: it is an approximation, no tokenizer is used. A document never exceeds its size. When the README does not fit, the document ends with a line that says so, and `index.json` has `"complete": false`.

[index.json](https://fabriziosalmi.github.io/repodocs/index.json) has, for every repository, the description, the language, the topics and the path, size and SHA-256 of each document.

Who maintains these projects is in [identity](https://fabriziosalmi.github.io/identity/llms.txt).

## What is in, and what is not

- Public repositories that are not forks, not archived and not disabled. This one is left out too.
- The list comes from GitHub's public API. Each README is downloaded without credentials, as anybody could, so a private repository cannot be read. If the list ever contains one, the build stops and writes nothing.
- Badges, images and HTML are removed and relative links become absolute. Code blocks stay as they are and are never cut in half.
- Known token formats and email addresses are replaced, example ones included, except addresses on example domains.
- Invisible and bidirectional characters are removed.

The documents are a copy for quick reading: the repository is the source, and its license applies to the text. A repository that becomes private, archived or deleted leaves the site at the next run, but its earlier documents stay in the git history.

## Build

Python 3.9 or newer, standard library only.

```sh
python3 -I tests/test_build.py   # the tests, no network
python3 -I build.py              # rebuild docs/
python3 -I build.py --verify     # check docs/ against its index, no network
```

`build.py` writes nothing until every check has passed, then replaces `docs/` as a whole. It refuses a list that lost more than a fifth of the repositories, unless you pass `--allow-shrink`.

A workflow runs it every Monday, commits what changed and publishes the site.

## License

MIT for the code, see [LICENSE](LICENSE).
