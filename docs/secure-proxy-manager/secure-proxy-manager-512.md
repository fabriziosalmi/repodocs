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
through one point they control: block domains and IP ranges, optionally allow
only an explicit list of destinations, inspect requests against WAF rules, and
see which client reached what. The proxy, the WAF and the data run on your
host. By default dnsmasq forwards lookups to public resolvers
(`DNS_UPSTREAM_1..3`), and the backend asks GitHub for the latest release
every 6 hours.

Malicious requests get **403**'d at the proxy by the WAF; benign traffic passes. Every category is verified with an adversarial test suite. See Tested like an attacker.

Click the screenshot for a 30-second tour of the dashboard.

[Cut here. The rest is in the README at the source.]
