# Local Document Assistant

Search pasted documents using BM25 ranking and optionally generate an answer from retrieved passages with a local Ollama model.

## Run

Requires Python 3.9+. Search works without Ollama. For generated answers, run Ollama with `qwen3:30b` installed.

```bash
python3 app.py
```

Open http://127.0.0.1:8765 and select **Load example**. Separate document sections with lines beginning `## Title`. Search results include passage IDs and source titles.

## Design

```text
Browser → local API → text chunks → BM25 ranking → passages
                                             → optional Ollama answer
```

This is lexical retrieval, not embedding-based semantic search. It accepts pasted text, not PDF files. Generated answers and citations can be incorrect. The application filters citation IDs to retrieved passages but cannot verify that a claim follows from them.

## Test

```bash
python3 -m unittest -v
```

MIT license. See [LICENSE](LICENSE).
