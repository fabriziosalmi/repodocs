# scanprivacy

URL in, findings graph + remediation out. Passive, legit-only EU privacy conformance engine (GDPR / ePrivacy / AI Act).

- Source: https://github.com/fabriziosalmi/scanprivacy
- Site: https://scanprivacy.org/
- Language: Python
- License: AGPL-3.0
- Topics: ai-act, compliance, cookie-consent, eprivacy, gdpr, playwright, privacy, privacy-engineering, python, security

**URL in, findings graph and remediation out.** A deterministic engine for
passive privacy conformance observation (GDPR / ePrivacy / AI Act), usable from
the command line or as an HTTP API.

```bash
pipx install scanprivacy        # or: uv tool install scanprivacy, or pip install scanprivacy
scanprivacy install-browser      # the package brings the driver, not the browser
```

The second line is not optional and is the one people miss. Without it the
first scan fails; `scanprivacy` will tell you so in one line rather than a traceback,
but it is cheaper to read it here.

```bash
scanprivacy scan https://example.org --pages 5 --pdf report.pdf --json evidence.json
scanprivacy --lang it scan https://example.org --pdf rapporto.pdf   # same engine, Italian report
scanprivacy verify evidence.json      # recompute every digest: is this the evidence the report describes?
scanprivacy diff before.json after.json    # resolved / new / persisting, with the age of what is still open
scanprivacy scan https://example.org --repeat 5   # 5 loads: how many showed each finding, grade of the worst load
scanprivacy serve --port 8099
```

```bash
curl -X POST localhost:8099/v1/scans -d '{"url":"https://example.org"}' -H 'content-type: application/json'
curl localhost:8099/v1/scans/<id>/graph              # nodes and edges
curl localhost:8099/v1/scans/<id>/report?lang=it     # markdown, any available language
curl localhost:8099/v1/scans/<id>/report.pdf?lang=en # PDF with the full evidence
curl localhost:8099/v1/scans/<id>/inventory          # recipients, shaped for an Art. 30 record
```

### Running the API anywhere but loopback

The engine fetches URLs on request and identifies itself with a User-Agent
naming the operator and their contact address. An open instance is therefore
not merely something a stranger can consume: requests it makes arrive at
third-party sites **in your name**, and the site owner receiving them has no
way to tell you did not send them.

So `scanprivacy serve` refuses to start on any bind other than loopback without a
key, and exits 2:

```bash
export SCANPRIVACY_API_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(32))')
scanprivacy serve --host 0.0.0.0 --port 8099

curl -H "X-API-Key: $SCANPRIVACY_API_KEY" localhost:8099/v1/rules     # or Authorization: Bearer
curl localhost:8099/healthz                                     # open: reports the posture, never the key
```

`/healthz` is deliberately unauthenticated and carries the AGPL section 13
source offer, because it is the one endpoint every network user can already
reach. If you run a **modified** build as a service, point `SCANPRIVACY_SOURCE_URL` at
your own source: your users are owed yours, not ours.

Three limits protect the host, all environment-tunable: `SCANPRIVACY_MAX_CONCURRENT_SCANS`
(default 3, each scan is a Chromium), `SCANPRIVACY_MAX_SCANS_IN_FLIGHT` (50, beyond
which submissions get `429` with `retry-after` rather than an id they can
poll), and `SCANPRIVACY_SCAN_RETENTION` (200 results kept in memory; older ones are
read from disk, and an entry that failed to persist is never evicted).

Targets are checked three times. Before the fetch, the hostname is resolved and
every address behind it must be public: a name whose A record points at the
cloud metadata address is the technique, not an edge case. While the scan runs,
the browser, the robots.txt reader and the TLS probe can only reach the network
through a local egress proxy that resolves each name itself, requires every
address to be public, and connects to the address it checked, so a redirect, a
sub-resource, a WebSocket or a rebound name never gets a connection to a private
address in the first place. After the scan, the addresses actually reached are
checked once more, and a result that touched a private address is discarded
rather than returned.

The proxy is a second line, not a substitute for network policy: run the
container with egress to private ranges denied (see `docs/deploy.md`).

The command line has no such check, deliberately: there the operator chose the
target, and refusing `http://localhost:8000` would break the ordinary act of
checking a site before deploying it.

## Where it comes from

This is the deterministic core extracted from three strands of work:

- **privacy-pa**: passive observation, declarative rules, citable evidence, the
  register a public body can act on. The method survives here, generalised
  beyond Italian municipalities.
- **agssh / AGSSH-STD-001**: fail-closed posture, severities, verdicts:
  *nothing is green unless it was observed to be green*. An unreachable site is
  `INCONCLUSIVE`, never conformant.
- **a week of `privacy:` commits** across the author's repositories (Art. 13
  notice, footer link, meta-CSP, processor lists): the catalogue of fixes,
  reported here next to each finding.

## What makes it different

**Rules are generic; facts live in data.** privacy-pa had one rule per tracker,
so every new tracker meant a new rule. Here a rule says *"a third party with
terminal access was contacted before consent"* and the facts about each vendor
live in [`knowledge/vendors.yml`](https://github.com/fabriziosalmi/scanprivacy/blob/main/src/scanprivacy/knowledge/vendors.yml). Adding a
vendor is a data change, never code, never a rule.

**It reads the site's own documents.** The engine compares what a site
*declares* with what it *does*. That gap (`PM-DIS-01`) is the finding an
authority acts on, and it needs no judgement: either the notice names that
recipient, or it does not.

**Findings carry no sentences.** A scan result holds canonical values, catalogue
keys and parameters. Sentences are assembled at render time, so the same scan
produces an English and an Italian report, with the same evidence digest,
without observing the site twice.

## More than one page

```bash
scanprivacy scan https://example.org --pages 5
```

One page is not a site. A tracker that only runs on the contact form, an embed
that only appears on an article, a CDN pulled in by a single template: a
single-page scan does not know they exist. On the pilot site, moving from one
page to five surfaced `cdnjs.cloudflare.com` (loaded only on `/chi-siamo`)
and with it two findings that had been invisible.

Selection is **deterministic**: one page per kind (contact, form, services,
about, article…), then a leaf page, then the main navigation, ordered by kind,
depth and URL. The same site yields the same pages on every run, which is what
keeps `scanprivacy diff` honest, because otherwise it would report churn that never happened.

The engine follows links **from the entry page only**. A conformance check is
not a crawl, and a crawl needs a conversation with the site owner that a scan
does not have. Downloads, feeds, pagination, legal documents (they have their
own reader) and anything that changes state (`/logout`, `/checkout`, `/wp-admin`)
are never requested. At most one page load per second per host.

Each finding says which pages produced it: "on every page" and "only on the
contact form" are different problems with different fixes.

## The refusal pass (opt-in, separate document)

```bash
scanprivacy consent-pass https://example.org --pdf refusal.pdf
```

Everything else in this engine observes a visitor who has not decided and never
touches the page. This one mode does: it refuses the consent the site itself
offers, reloads, and compares. It is a **separate command producing a separate
document with a separate declared method**. The standard report does not gain a
word because this exists, and never claims to cover it.

**Why refusal rather than acceptance.** What happens after "Accept" is roughly
what everyone expects.

[Cut here. The rest is in the README at the source.]
