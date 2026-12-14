# small-worlds

Chronologically ordered, prerequisite-linked Italian Q&A dataset engineered to fit every answer inside a single RFC 1035 DNS TXT record (<=255 UTF-8 bytes).

- Source: https://github.com/fabriziosalmi/small-worlds
- Language: Python
- Topics: dataset, dns, italian, knowledge-graph, question-answering, rfc1035

A chronologically ordered, prerequisite-linked Italian Q&A reference dataset covering 1,380 fundamental concepts across 15 domains of knowledge, engineered so every answer fits inside a single RFC 1035 DNS TXT `<character-string>` (at most 255 UTF-8 octets).

## Quick Start

### 1. Load the dataset in Python (zero dependencies)

```python
import json

with open("data/full/all_definitions.jsonl", encoding="utf-8") as f:
    records = [json.loads(line) for line in f]

print(len(records), records[0]["question"], "->", records[0]["answer"])
```

### 2. Query the dataset over live DNS locally

Start the included CoreDNS container (bound to `127.0.0.1:1053`) and query any concept by slug or canonical ID:

```bash
make dns-serve
```

In another terminal:

```bash
dig +short TXT big-bang.qa.small-worlds.example @127.0.0.1 -p 1053
dig +short TXT _q.big-bang.qa.small-worlds.example @127.0.0.1 -p 1053
dig +short TXT _meta.big-bang.qa.small-worlds.example @127.0.0.1 -p 1053
dig +short TXT ast-001.qa.small-worlds.example @127.0.0.1 -p 1053
```

### 3. Validate and run tests

```bash
make check
```

## Design Principles

- **Native Italian Q&A**: every entry pairs a natural, grammatically complete Italian question (`question`) with a self-contained encyclopedic answer (`answer`), free of translationese and filler.
- **DNS TXT wire-compliant (`<= 255` UTF-8 bytes)**: every `answer` is verified at the byte level (`40 <= len(utf8) <= 255`, current range `194..251` bytes) so it can be served as a single unsplit DNS `TXT` record under `<slug>.<origin>` with a `CNAME` alias from `<id>`.
- **Chronologically ordered**: entries are placed at the year of emergence or first formulation and sorted strictly by `(year, id)`.
- **Prerequisite DAG**: each concept lists only earlier concepts in `prerequisites`; forward references, cycles, duplicate concepts, non-canonical discipline aliases, and retired IDs fail validation.
- **Semantic training anchors**: structural prefix tokens (`<PHY>`, `<ERA:MODERN>`, `<L3>`, `<HUB>`) are derived deterministically from metadata and graph topology.
- **Deterministic builds**: all derived artifacts under `data/` and `metadata.json` (including the SOA serial in `data/dns/small-worlds.zone`) are deterministically generated from `seeds/` and verified against drift in CI.

## Dataset Metrics (v1.0.0)

All values below are measured directly on the 1,380 validated seed records (`make check`, 0 errors).

[Cut here. The rest is in the README at the source.]
