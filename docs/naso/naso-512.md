# naso

Self-hosted breach and dark-web exposure monitoring: ingest leaks, correlate identities, triage with a local LLM. Your infrastructure, your data.

- Source: https://github.com/fabriziosalmi/naso
- Site: https://fabriziosalmi.github.io/naso/
- Language: Python
- License: AGPL-3.0
- Topics: celery, dark-web, data-breach, elasticsearch, fastapi, incident-response, local-llm, mcp, osint, python, security-tools, self-hosted, threat-intelligence, tor

# NASO Forensic Engine

    **Breach and dark-web exposure monitoring, self-hosted**

    Ingest, correlate identities, and triage with a local LLM — on infrastructure you control.

**NASO** watches breach corpora, paste sites, public GitHub, Telegram channels and
onion services for your organisation's exposure, correlates what it finds into
identities, and triages it with a language model you run yourself. Every
component — database, search index, object store, LLM — runs in your own Compose
stack; nothing leaves it. That is the whole design constraint: this software
handles other people's personal data, and the safest place for it is somewhere
you can point at.

> [!IMPORTANT]
> **Authorised and defensive use only.** NASO is a dual-use tool. It is built for
> monitoring your own organisation's exposure, incident response, and engagements
> you have written authorisation to perform. Finding a credential in a breach
> corpus does not entitle you to use it, and scanning infrastructure you do not
> own is a criminal offence in most jurisdictions.
>
> Breach data is **personal data**. If you deploy NASO you are the data
> controller under the GDPR and equivalent regimes, with everything that implies.
>
> Read **[LEGAL.md](https://github.com/fabriziosalmi/naso/blob/main/LEGAL.md)** before pointing NASO at anything.

## See it in 69 seconds

*Click the image to watch: sign-in, live dashboard, the identity graph, dark-web recon over Tor, the tamper-evident audit ledger and the local AI co-analyst.

[Cut here. The rest is in the README at the source.]
