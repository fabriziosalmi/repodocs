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

[Cut here. The rest is in the README at the source.]
