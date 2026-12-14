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

[Cut here. The rest is in the README at the source.]
