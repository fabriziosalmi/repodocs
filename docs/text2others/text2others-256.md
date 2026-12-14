# text2others

Air-gapped single-file universal text and binary data converter (66 formats)

- Source: https://github.com/fabriziosalmi/text2others
- Site: https://fabriziosalmi.github.io/text2others/
- Language: HTML
- License: MIT

Self-contained, air-gapped universal text and binary data converter delivered as a single HTML file. Runs entirely in the browser over `file://` or GitHub Pages with zero external dependencies, zero network calls, and a browser-enforced Content-Security-Policy.

Live deployment: https://fabriziosalmi.github.io/text2others/

## Why text2others

- **Provably air-gapped**: single `index.html` file with `default-src 'none'; connect-src 'none'` CSP. Copy it onto an offline workstation and open it directly in any modern browser.
- **100 real formats**: 84 bidirectional formats (7,056 bidirectional pairs, 8,400 total `From -> To` combinations) plus 16 pure-JS cryptographic hashes and checksums that work even over `file://` where

[Cut here. The rest is in the README at the source.]
