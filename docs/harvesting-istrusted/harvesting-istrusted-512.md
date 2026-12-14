# harvesting-istrusted

Security research preprint: empirical evidence that behavioral bot mitigation is bypassable at the browser trust boundary (redacted, vendor-anonymised). CC BY 4.0.

- Source: https://github.com/fabriziosalmi/harvesting-istrusted
- Site: https://fabriziosalmi.github.io/harvesting-istrusted/
- Language: TeX
- Topics: bot-mitigation, bot-mitigation-bypass, bot-mitigation-systems, security-framework, waf, web-application-firewall, web-application-penetration-testing, web-application-security, web-application-testing

Empirical evidence that behavioral bot mitigation is bypassable at the browser
trust boundary.

This repository contains a security-research preprint and its LaTeX source. It
does **not** contain any exploit, bypass implementation, dataset, or tooling
(see What this repository does not contain).

- Paper (PDF): [`paper/harvesting-istrusted.pdf`](https://github.com/fabriziosalmi/harvesting-istrusted/blob/main/paper/harvesting-istrusted.pdf)
- Source: [`paper/main.tex`](https://github.com/fabriziosalmi/harvesting-istrusted/blob/main/paper/main.tex), [`paper/references.bib`](https://github.com/fabriziosalmi/harvesting-istrusted/blob/main/paper/references.bib)

The affected product and vendor are intentionally not named. See
[DISCLOSURE.md](https://github.com/fabriziosalmi/harvesting-istrusted/blob/main/DISCLOSURE.md) for the full coordinated-disclosure record.

## Summary

Behavioral bot-mitigation systems (the dominant commercial behavioral CAPTCHA
products and challenge-based edge gates) rely on the DOM `isTrusted` flag to
tell genuine hardware input from synthetic automation. The flag is set by the
browser engine and cannot be forged from page JavaScript, which makes it the
de-facto trust anchor of the whole behavioral-detection paradigm.

The paper shows that the Chrome DevTools Protocol (CDP) routinely produces
`isTrusted=true` events at the browser-process layer, below the JavaScript
sandbox, and that this property is the

[Cut here. The rest is in the README at the source.]
