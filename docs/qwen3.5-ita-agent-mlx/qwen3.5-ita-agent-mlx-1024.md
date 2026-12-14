# qwen3.5-ita-agent-mlx

Agenti italiani per strumenti MCP addestrati da Qwen3.5 in MLX: ambienti, harness, valutazione e training

- Source: https://github.com/fabriziosalmi/qwen3.5-ita-agent-mlx
- Site: https://huggingface.co/fabriziosalmi/Qwen3.5-2B-ita-agent-MLX-8bit
- Language: Python
- License: Apache-2.0
- Topics: ai-agents, apple-silicon, evaluation, fine-tuning, function-calling, italian, italian-language, llm, local-llm, lora, mcp, mlx, model-context-protocol, nlp, qwen, qwen3, rejection-sampling, synthetic-data, tool-calling

Piccoli modelli Qwen3.5 addestrati come agenti italiani per strumenti MCP e terminale, interamente in
[MLX](https://github.com/ml-explore/mlx) su Apple Silicon. Qui c'è il codice che ha costruito e misurato i due
modelli pubblicati:

- [`fabriziosalmi/Qwen3.5-2B-ita-agent-MLX-8bit`](https://huggingface.co/fabriziosalmi/Qwen3.5-2B-ita-agent-MLX-8bit)
- [`fabriziosalmi/Qwen3.5-0.8B-ita-agent-MLX-8bit`](https://huggingface.co/fabriziosalmi/Qwen3.5-0.8B-ita-agent-MLX-8bit)

L'agente legge e scrive file, gestisce note e appuntamenti, calcola date e IVA con gli strumenti, legge
pagine web, chiede conferma prima di cancellare o modificare dati, e risponde in italiano anche in una
semplice chat. Non è un modello per programmare. Tutto (generazione dei dati, training, valutazione) è girato
su due Mac mini M4 da 16 GB: nessuna GPU a noleggio, e nessun output di modelli chiusi nei dati di training.

La demo qui sopra mostra tre task veri del test congelato, eseguiti dal Qwen3.5-2B originale (senza harness,
come si usa di solito) e dal 2B addestrato con il suo harness; la genera `scripts/demo.py` leggendo i file di
`results/release/`, e ogni verdetto è verificato sui dati della corsa.

Cosa c'è nel repository:

- ambienti MCP deterministici, serviti come veri server MCP nello stesso processo (file, note, calendario,
  web, terminale, strumenti italiani per date e tasse, e due server usati solo nel test);
- un loop dell'agente con un harness leggero attorno al modello, e la valutazione di ogni traiettoria con
  controlli sullo stato degli ambienti e sulla risposta;
- set di valutazione congelati, e i risultati per task dei modelli pubblicati;
- mondi generati e famiglie di task che producono conversazioni di training verificate, per rejection
  sampling da un teacher Qwen3.5, con i filtri applicati;
- fine-tuning LoRA di Qwen3.5 in MLX, su un Mac o su due collegati come ring MLX.

## Risultati

Decodifica greedy, modelli MLX a 8 bit, thinking spento. Un task è superato solo se lo stato degli ambienti
e la risposta passano i loro controlli. Ogni numero qui sotto è calcolato dai file in `results/release/`.
"Harness" è l'insieme di flag usato al rilascio, `intent+append+lint+replace+noedit+gate+hide+cal2` (vedi
Harness dell'agente); "nessuno" è il normale uso di mlx-lm con un system prompt.

| Modello | test, harness | test, nessuno | dev, harness | dev, nessuno | fresh5, harness |
|---|---|---|---|---|---|
| Qwen3.5-0.8B originale | 32/112 | 26/112 | 19/88 | 12/88 | 33/296 |
| Qwen3.5-0.8B-ita-agent | 49/112 | 41/112 | 54/88 | 38/88 | 204/296 |
| Qwen3.5-2B originale | 48/112 | 58/112 | 38/88 | 37/88 | 96/296 |
| Qwen3.5-2B-ita-agent | 66/112 | 63/112 | 65/88 | 55/88 | 233/296 |
| Qwen3.5-4B originale | 72/112 | | | | |

Test dei segni appaiati sugli stessi task, con l'harness:

| Confronto | Set | Vinti / persi | p |
|---|---|---|---|
| 2B-ita-agent contro 2B originale | test | +27 / -9 | 0,004 |
| 0.8B-ita-agent contro 0.8B originale | test | +24 / -7 | 0,003 |
| 2B-ita-agent contro 0.8B-ita-agent | test | +23 / -6 | 0,002 |
| 2B-ita-agent contro 4B originale | test | +17 / -23 | 0,43 |
| 2B-ita-agent contro 2B originale | fresh5 | +142 / -5 | < 0,001 |
| 0.8B-ita-agent contro 0.8B originale | fresh5 | +178 / -7 | < 0,001 |

Come leggerli:

- **test** (112 task in `eval/test/`) è il numero principale: scritto prima del training e letto una sola
  volta, dopo che ogni scelta era fatta.

[Cut here. The rest is in the README at the source.]
