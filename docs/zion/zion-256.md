# zion

High-performance TLS reverse proxy with built-in WAF, written in Rust.

- Source: https://github.com/fabriziosalmi/zion
- Site: https://fabriziosalmi.github.io/zion/
- Language: Rust
- License: Apache-2.0
- Topics: edge, edge-computing, edge-gateway, reverse-proxy, rust, rustls, rustls-pemfile, server-name-indication, tls, tls-certificate, tokio, waf, web-application-firewall, web-application-security

# Zion Edge Gateway

The SLSA / cosign provenance above covers the **default** release binaries. A `--features fips` build is a manual, currently unattested build; see [fips.md](https://github.com/fabriziosalmi/zion/blob/master/docs/security/fips.md#compliance-posture-summary).

**Zion is a single-binary TLS reverse proxy with a built-in WAF, RAM cache, and a
sovereign edge toolkit, written in Rust.** It terminates TLS 1.3, scans every
request with a zero-regex WAF, serves hot assets from a two-level in-RAM cache,
and proxies the rest to your

[Cut here. The rest is in the README at the source.]
