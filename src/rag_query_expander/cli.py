"""CLI for rag-query-expander."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import QueryExpander


def build_parser():
    p = argparse.ArgumentParser(
        prog="rag-query-expander", description="Deterministically expand a search query."
    )
    p.add_argument("query")
    p.add_argument("--max-expansions", type=int, default=3)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    result = QueryExpander(max_expansions=args.max_expansions).expand(args.query)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(result["expanded"])
        for sub in result["subqueries"]:
            print(f"- {sub}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
