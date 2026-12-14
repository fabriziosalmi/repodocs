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

[Cut here. The rest is in the README at the source.]
