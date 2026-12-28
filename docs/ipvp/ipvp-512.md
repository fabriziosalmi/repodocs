# ipvp

Decentralized dual-stack (IPv4/IPv6 + port) naming and transport protocol with offline AES-256-GCM admission, Ed25519 delegation, Kademlia routing, and mandatory TLS 1.3 / QUIC public-key pinning.

- Source: https://github.com/fabriziosalmi/ipvp
- Language: Go
- License: MIT
- Topics: decentralized, dht, dns, ed25519, go, ipv6, kademlia, networking, p2p, quic, security, tls

# IPVP v0.11.0

Decentralized dual-stack (IPv4/IPv6 + explicit per-service port) naming and transport protocol with offline-shared AES-256-GCM network admission, multi-hop Ed25519 delegation, parent-signed zone revocation, 256-bucket Kademlia routing, and mandatory TLS 1.3 / native QUIC public-key pinning.

`Go 1.26` · `Ed25519` · `AES-256-GCM` · `TLS 1.3` · `QUIC (alpn=ipvp/1)` · `104 tests + 11 fuzz targets (-race)` · `83.7% coverage` · `54 Go files (<= 490 LoC)`

## Table of Contents

1. Overview & Architecture
2. Design Invariants & Comparison
3. Threat Model
4. Real-World Use Cases
5. Quick Start
6. Binary Wire Format & Envelopes
7. Resolution & Delegation Flow
8. CLI Reference (31 Subcommands)
9. Preferred Port Registry
10. Live Cross-Host Verification
11. Quality Gates, Coverage & Module Layout
12. Known Boundaries & Roadmap

## Overview & Architecture

IPVP needs no central DNS hierarchy, domain registrar, or Certificate Authority: every root identity is anchored directly to a self-certifying Ed25519 public key (`zone_id = base32(sha256(pubkey)[:10])`). Services publish opaque, signed binary TLV records carrying explicit `(family, ip, port, priority, weight)` endpoints, optional multi-hop delegations, and mandatory target public keys verified in constant time during TLS 1.3 and native QUIC handshakes.

### Minimal Dependencies

- Go `1.26` standard library (`crypto/ed25519`, `crypto/aes`, `crypto/cipher`, `crypto/tls`, `crypto/subtle`)
- `github.com/quic-go/quic-go v0.67.0` (native QUIC transport with Ed25519 pinning)
- `rsc.io/qr v0.2.0` (scannable Unicode

[Cut here. The rest is in the README at the source.]
