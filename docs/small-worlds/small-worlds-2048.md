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

### Text, Readability, Entropy, and DNS Wire Density

| Metric | Measured Value | Notes |
|--------|----------------|-------|
| Total concepts | **1,380** | Native Italian Q&A, 0 duplicates, 0 generated filler, 15.1% non-Western (208/1,380) |
| `answer` UTF-8 bytes | **min 194 / median 234 / max 251** (mean 232.4) | 91.1% mean utilization of RFC 1035 255-byte cap (4-byte minimum headroom) |
| UTF-8 accent overhead | max **+14 B** | Measured byte-level compliance is mandatory for Italian text |
| `answer` word count | **min 22 / median 34 / max 45** (mean 33.9) | Dense, self-contained 1-2 sentence encyclopedic definitions |
| `question` length | median **81 B** (23-107 B), median **12 words** (5-17) | Always fits inside a single `_q.<slug>` TXT record |
| Italian Gulpease readability | median **44.6** / mean **46.2** | 40-60 band corresponds to technical / university-level Italian |
| Lexical diversity (`answer_ttr`) | **0.2947** (combined Q+A `it_ttr`: 0.2331) | Per-answer unique token ratio **0.9241**, 0 repeated 3-token incipits (`>= 4`) |
| Shannon entropy | **H1 11.3150** bits/token · **H(w2\|w1) 3.7030** bits | Corpus zlib compression ratio **0.4122** (measured via `make entropy`) |
| Historical attribution | **83.3%** `author` (1,150), **47.6%** `source_work` (657) | Remaining entries cover natural or collective phenomena (`null`) |

### Structural Coverage, Prerequisite DAG, and Exports

| Dimension | Measured Distribution |
|-----------|-----------------------|
| Complexity levels (L1-L5) | L1: **130** (9.4%) · L2: **283** (20.5%) · L3: **271** (19.6%) · L4: **597** (43.3%) · L5: **99** (7.2%) (`levels_norm_h`: **0.8814**) |
| Temporal coverage | 9 eras from -13.8B years to 2024 (**110** entries from 2000+, **72** from 2010+, **30** from 2020+, `eras_norm_h`: **0.9074**) |
| Categories (15) | **15/15 categories have >= 82 entries** (82 to 132, max/min ratio 1.61x, `categories_norm_h`: **0.9971**) |
| Disciplines (83) | **83/83 disciplines have >= 6 entries** (0 singletons, 0 thin disciplines) |
| Prerequisite DAG | **1,825** directed edges (1.32/node), max depth **37**, **26.6%** cross-category, **45** roots, **84** hubs, **0** isolated nodes |
| DNS zonefile (`data/dns/`) | **6,855** verified RRs (`TXT`, `_q`, `_meta`, `_prereq`, `CNAME` + `SOA`/`NS`/`A` glue) |
| Training export (`data/training/`) | **10,995** formatted Italian examples across 8 task formats (`data/training/all_training.jsonl`) |
| Evaluation suite (`data/benchmark/`) | **4,284** deterministic (`seed=42`) DAG-grounded LLM eval items (`dag_prerequisite_mcq`: 1,335, `temporal_ordering`: 300, `multihop_chain`: 1,269, `atomic_qa_255b`: 1,380) |

## Temporal Eras

| # | Seed File | Era Key | Year Range |
|---|-----------|---------|------------|
| 1 | `01_origins.jsonl` | `origins` | -14,000,000,000 to -10,000 |
| 2 | `02_ancient_civ.jsonl` | `ancient_civ` | -10,000 to -600 |
| 3 | `03_classical.jsonl` | `classical` | -600 to 500 |
| 4 | `04_medieval.jsonl` | `medieval` | 500 to 1400 |
| 5 | `05_renaissance.jsonl` | `renaissance` | 1400 to 1600 |
| 6 | `06_scientific_rev.jsonl` | `scientific_rev` | 1600 to 1800 |
| 7 | `07_industrial.jsonl` | `industrial` | 1800 to 1900 |
| 8 | `08_modern.jsonl` | `modern` | 1900 to 1950 |
| 9 | `09_contemporary.jsonl` | `contemporary` | 1950 to 2026 |

## Categories

| Code | Category | Example Disciplines |
|------|----------|---------------------|
| `PHY` | Physics | mechanics, thermodynamics, electromagnetism, optics, quantum, relativity, particle_physics |
| `MAT` | Mathematics | arithmetic, geometry, algebra, calculus, analysis, logic, probability, topology, number_theory |
| `CHE` | Chemistry | general, organic, materials |
| `BIO` | Biology | evolution, genetics, anatomy, ecology, microbiology, botany, neuroscience |
| `GEO` | Earth Sciences | geology, geodesy, meteorology |
| `AST` | Astronomy | cosmology, observational, planetology, orbital_mechanics |
| `MED` | Medicine | anatomy, diagnosis, surgery, pharmacology, epidemiology, immunology, microbiology |
| `INF` | Computer Science | theory, algorithms, architecture, cryptography, networking, software, ai |
| `ING` | Engineering | mechanical, civil, electrical, materials |
| `FIL` | Philosophy | metaphysics, epistemology, ethics, logic |
| `SOC` | Social Sciences | sociology, economics, psychology, anthropology, linguistics |
| `STO` | History | events, institutions |
| `ART` | Art | painting, sculpture, architecture, photography, decorative, design, mixed |
| `LET` | Literature | epic, drama, poetry, novel |
| `MUS` | Music | theory, notation, composition, genre, instruments, technology |

## Record Schema (v1.0)

Each line in `seeds/*.jsonl` conforms to `schema.json`:

[Cut here. The rest is in the README at the source.]
