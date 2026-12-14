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
sub-resource, a WebSocket or a rebound name never gets a

[Cut here. The rest is in the README at the source.]
