# secure-proxy-manager

Secure proxy solution with filtering, real-time monitoring and a modern web UI.

- Source: https://github.com/fabriziosalmi/secure-proxy-manager
- Site: https://fabriziosalmi.github.io/secure-proxy-manager/
- Language: Go
- License: MIT
- Topics: content-filtering, dns-filtering, egress-filtering, homelab, icap, proxy, proxy-configuration, proxy-tool, secure-web-gateway, self-hosted, squid, squid-proxy, squid-proxy-security, ui, waf

Documentation: <https://fabriziosalmi.github.io/secure-proxy-manager/>

Secure Proxy Manager (SPM) is a self-hosted forward proxy for a home, lab or
small-office network. It runs as one Docker Compose stack: a Squid forward
proxy, a Go WAF that Squid calls over ICAP, a dnsmasq resolver that sinkholes
blocked domains, a Go backend with a REST API, and a React web UI.

It is for an operator who wants every client's outbound HTTP and HTTPS to pass
through one point they control: block domains and IP

[Cut here. The rest is in the README at the source.]
