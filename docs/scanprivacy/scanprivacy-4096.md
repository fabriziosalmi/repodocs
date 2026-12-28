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
authority looks at. Whether the notice names a recipient can be read off the
text; whether it covers it with a category, which Art. 13 also allows, is left to
the reader and said so.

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
what everyone expects. What happens after "Reject" is where a banner turns out
to be theatre, and it is the one thing passive observation can never see: before
any choice, "tracking is running" and "tracking is running because the refusal
was ignored" look identical.

**The engine never guesses.** It interacts only with consent platforms listed in
[`knowledge/consent.yml`](https://github.com/fabriziosalmi/scanprivacy/blob/main/src/scanprivacy/knowledge/consent.yml), only through the
refusal path their own vendor documents, and only after the platform's own
readiness check passes. One action: one documented call, or one click on the
single control the vendor publishes. No searching for a button whose text
resembles "Reject", no second attempt with a different method, no navigation.
Clicking blindly on somebody else's site is how a scanner empties a cart or logs
a user out; "unlikely" is not a standard.

An unrecognised platform is a **result, not something to hide**: the report says
a consent mechanism was present, that no documented refusal path is known for
it, and that no conclusion about post-refusal behaviour can be drawn. The
document reproduces the platform, the method, the verbatim expression evaluated
and the vendor's documentation URL, so a reader can confirm the supported path
was used.

A refusal expressed by an automated agent measures the technical behaviour of
the mechanism. It is not the exercise of a data subject's will, and the document
says so.

## Identity surface

The same scan that a DPO asked for also answers questions an access team owns,
without a second tool and without a second visit. Passively observable, and
therefore covered:

- **Identity providers actually contacted** (Entra ID, Okta, Auth0, Sign in with
  Google or Apple, SPID, Keycloak). An IdP receives *who the user is*, not merely
  that a visitor arrived, so it is a recipient like any other: the transfer and
  disclosure rules already reach it. Adding them was a data change, not a rule.
- **Session cookie hygiene**: a session identifier without `HttpOnly` is
  readable by every script on the page, and if it identifies a signed-in user
  whoever obtains it can take over the session. The cookie is recognised by name. Without `Secure`,
  one plain-HTTP request discloses it.
- **Login form posture**: a password field on a page served over plain HTTP, a
  form posting credentials to another domain, a credential page that can
  be framed by another site.

Not covered, deliberately: multi-factor policy, password rules, role models.
None are observable from outside, and inventing them would be worse than
omitting them. No form is ever filled or submitted, nothing is authenticated,
and no administrative path is probed: only what the page itself exposes to a
visitor who opens it. A test asserts that guarantee against the source.

## Reproducibility

A report that cannot be re-derived is an opinion. Every scan carries:

- **configuration digests** (ruleset, knowledge base, catalogues): stable. Same
  digests and same target means the same analysis was applied. They make two
  scans comparable, and they are what a client can pin in a contract.
- **an evidence digest**: SHA-256 of the canonical JSON of the observation. It
  ties the report to the attached evidence. It is *not* stable across runs
  (sites change), which is exactly what makes it possible to prove that they did.
  `scanprivacy verify` recomputes all of them.
- **full evidence in the PDF**: every request with its time in milliseconds from
  the start of navigation, cookies with their attributes, storage, headers, the
  certificate with its fingerprint, and every document read with the SHA-256 of
  its extracted text and the passages that satisfied each Art. 13 element.
- **independent verification steps per finding**: what to do with a browser and
  `curl` to obtain the same result *without this tool*. A finding nobody can
  check alone is worth nothing: the first thing a supplier says is "your
  scanner is wrong".

## For whoever reads the report

Each finding carries, besides the legal reference: the **owner** who can close
it (dpo / cto / sysops / security / legal / procurement), a **priority** P1 to P5
(severity corrected for effort, so a high finding fixable in ten minutes comes
first), a **quick win** marker, its technical **domain**, and a **control
mapping** to GDPR, ePrivacy, the AI Act, NIS2, ISO/IEC 27001:2022, ISO/IEC
27701, SOC 2 and AgID measures
([frameworks.yml](https://github.com/fabriziosalmi/scanprivacy/blob/main/src/scanprivacy/knowledge/frameworks.yml)). The mappings orient the
work; they do not attest conformity to those schemes.

## Languages

English is the source language; Italian ships alongside it. German, French,
Spanish and Portuguese are additions of a directory, not of code:

```text
i18n/locales/<lang>/
  ui.yml           labels, legends, summary sentences, verification steps, remediation patterns
  rules.yml        one title, description and fix per rule
  vendors.yml      the aliases used to recognise a vendor in a notice written in that language
  references.yml   how each legal reference is written
```

Three properties hold by test: every key English has exists in every other
locale, every canonical value has a label in every locale, and no rendered
report contains an unresolved key.

Language and **jurisdiction** are kept apart on purpose: a report written in
Italian for a German controller should cite the TDDDG, not the Italian Privacy
Code. References are keys (`gdpr:13.1.f`, `it:privacy-code:122`), so a
jurisdiction pack is added next to `it:` without touching a single rule.

## In continuous integration

```yaml
permissions:
  contents: read
  security-events: write

steps:
  - uses: actions/checkout@v4
  - uses: fabriziosalmi/scanprivacy@v1
    with:
      url: https://www.example.org
      fail-on: critical        # tighten to high, then not-conformant, as the backlog clears
      source-root: .
      badge-file: .github/badges/privacy.svg
```

A full example, with artefacts and a pull-request comment, is in
[examples/workflows/privacy-gate.yml](https://github.com/fabriziosalmi/scanprivacy/blob/main/examples/workflows/privacy-gate.yml).

### SARIF, and why it is worth more than a report

`scanprivacy scan --sarif out.sarif` emits SARIF 2.1.0, so findings land in GitHub's
Security tab (the queue developers already work from) instead of a PDF someone
has to remember to open. Three properties do the actual work:

- **Findings are anchored to the line that causes them.** In CI the repository
  is right there, so the engine looks for the observed host in the source and
  points the alert at `src/layouts/base.html:3`, not at "your website". Where
  the line only *names* the host (an allowlist, a CSP directive, a comment)
  the alert says so instead of pretending: a confident wrong line is worse than
  an honest "not found".
- **Fingerprints are stable and language-independent.** An alert that persists
  stays the same alert, one whose cause is removed **closes by itself**, and
  rendering a report in Italian does not create duplicates. The remediation
  lifecycle ends up tracked by the platform at no cost.
- **The fix travels with the alert.** The message carries the remediation
  summary and its numbered steps, because an alert nobody can act on gets muted.

`--fail-on` makes adoption survivable: block on `critical` today, tighten to
`high`, then to `not-conformant`, without ever pretending the rest is absent.

### Signed attestation

The reproducibility record lets a reader recompute every digest. It does not
stop someone from editing the report *and* the digest together. An attestation
closes that gap:

```bash
scanprivacy scan https://example.org --json evidence.json --pdf report.pdf \
  --attest attestation.intoto.json --sign cosign-keyless

scanprivacy verify-attestation attestation.intoto.json \
  --identity 'https://github.com/acme/site/.github/workflows/privacy.yml@refs/heads/main' \
  --oidc-issuer 'https://token.actions.githubusercontent.com'
```

Each link is independently checkable, and none of them requires trusting
whoever sent

[Cut here. The rest is in the README at the source.]
