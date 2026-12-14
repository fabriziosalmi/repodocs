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
- un loop dell'agente con un

[Cut here. The rest is in the README at the source.]
