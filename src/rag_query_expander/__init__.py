"""Deterministic query expansion."""

from .core import SYNONYMS, QueryExpander, expand_synonyms, hyde_prompt, split_subqueries

__version__ = "0.1.0"
__all__ = ["SYNONYMS", "QueryExpander", "expand_synonyms", "hyde_prompt", "split_subqueries"]
