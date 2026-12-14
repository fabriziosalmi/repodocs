# blacklists

Daily updated domains blacklist 🚫

- Source: https://github.com/fabriziosalmi/blacklists
- Site: https://fabriziosalmi.github.io/blacklists/
- Language: Python
- License: GPL-3.0
- Topics: banned-sites, blacklist, cybersecurity, cybersecurity-tools, dns-blocking, dns-filtering, security, waf

# Domains Blacklist

Daily updated domains blacklist, aggregated from curated upstream lists and
published with per-source attribution, verified licences and a public
false-positive cross-check.

> **What you are installing.** This is a single list, not a menu. Alongside
> advertising, tracking, malware and phishing it also blocks **gambling, piracy,
> streaming and adult** domains, because some upstream lists cover them. Roughly
> 6% of the list comes from the gambling, piracy and streaming sources alone, and
> a further **2.7% (about 143,000 domains) is adult content** - measured against
> the Universite Toulouse 1 Capitole reference list, since no upstream source
> here declares itself an adult blocklist. The live breakdown is published on the
> [site](https://fabriziosalmi.github.io/blacklists/#sources). If you want only
> the security categories, this list is not the right choice today.

## Downloads
- Pi-Hole, AdGuard, uBlock Origin:

```
https://github.com/fabriziosalmi/blacklists/releases/download/latest/blacklist.txt
```

- Squid: **[blacklist.txt](https://github.com/fabriziosalmi/blacklists/releases/download/latest/blacklist.txt)**
- Unbound: **[unbound_blacklist.txt](https://github.com/fabriziosalmi/blacklists/releases/download/latest/unbound_blacklist.txt)**
- Bind, PowerDNS (RPZ): **[rpz_blacklist.txt](https://github.com/fabriziosalmi/blacklists/releases/download/latest/rpz_blacklist.txt)**

## Daily Statistics

**Last Updated**: 2026-12-14 01:20 UTC

| Metric | Value |
|--------|-------|
| **Total Domains** | **4,742,405** |
| **Whitelisted** | 2,065 |
| **Sources** | 39 |
| **Daily Change** | +10,937 (+0.23%) |
| **Weekly Change** | -897,679 (-15.92%) |
| **Monthly Change** | -546,237 (-10.33%) |

*Statistics are automatically updated daily at midnight UTC*

### Compatibility
- **Windows**, **Mac**, **Linux** via the [uBlock Origin](https://github.com/gorhill/uBlock#ublock-origin) browser extension ([Firefox](https://addons.mozilla.org/it/firefox/addon/ublock-origin/) or [others browsers](https://ublockorigin.com))
- **iPhone** (Safari + DNS) via [AdGuard Pro for IOS](https://download.adguard.com/d/18672/ios-pro?exid=3ail29lmsdyc84s84c0gkosgo)
- **Android** via [AdGuard Pro for Android](https://adguard.com/it/adguard-android/overview.html)
- [PiHole](https://pi-hole.net/), [AdGuard Home](https://adguard.com/it/adguard-home/overview.html) and [Unbound](https://github.com/fabriziosalmi/blacklists/releases/tag/latest) **DNS filtering applications**
- **Proxies** like [Squid](http://www.squid-cache.org/) and **WAF** like [OPNsense](https://docs.opnsense.org/manual/how-tos/proxywebfilter.html)
- **DNS servers** like [BIND9](https://github.com/fabriziosalmi/blacklists/tree/main/docs#how-to-implement-the-rpz-blacklist-with-bind9) or [PowerDNS](https://github.com/PowerDNS/pdns)

### Features
- **Daily Updates**: Aggregated and deduplicated daily from all configured sources
- **Multiple Formats**: Plain domain list (`blacklist.txt`), Unbound (`unbound_blacklist.txt`), BIND9 RPZ (`rpz_blacklist.txt`)
- **Broad Compatibility**: Works with Pi-Hole, AdGuard Home, Unbound, BIND9, PowerDNS, Squid, uBlock Origin, and more
- **Whitelist Support**: [Submit domains for whitelisting](https://github.com/fabriziosalmi/blacklists/issues/new/choose)
- **FQDN Classifier**: A machine learning model to [predict bad domains](https://github.com/fabriziosalmi/fqdn-model) trained on this blacklist

## Contribute

- Propose additions or removals to the blacklist
- Enhance blacklist or whitelist processing
- Improve statistics and data analytics

## Credits

This project would not exist without the maintainers of the upstream lists it
aggregates.

[Cut here. The rest is in the README at the source.]
