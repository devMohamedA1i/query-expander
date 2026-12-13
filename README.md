# rag-query-expander

Deterministic query rewriter with synonym expansion, sub-query splitting, and HyDE templates.
Built with Python for RAG pipelines and local search, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Vocabulary mismatch kills recall: users say "fast db", documents say "database performance". Deterministic expansion improves matching without an LLM call.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Expand a query:

```bash
rag-query-expander "fix auth error fast" --json
```

3. Python API:

```python
from rag_query_expander import QueryExpander

print(QueryExpander().expand("fix auth error"))
```

## Architecture

A built-in synonym table expands domain terms, AND/OR/semicolon splitting yields sub-queries, and a HyDE template wraps the expanded query for hypothetical-document generation.

## Usage

CLI flags: positional `query`, `--max-expansions`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
