"""Deterministic query rewriting: synonyms, sub-queries, and HyDE templates."""

from __future__ import annotations

import re

SYNONYMS = {
    "fast": ["quick", "rapid", "performant"],
    "error": ["failure", "exception", "fault"],
    "config": ["configuration", "settings"],
    "auth": ["authentication", "authorization", "login"],
    "db": ["database"],
    "api": ["endpoint", "interface"],
    "delete": ["remove", "drop"],
    "create": ["make", "build"],
    "check": ["verify", "validate"],
    "fix": ["repair", "resolve"],
}
_TOKEN = re.compile(r"[a-z0-9]+")


def expand_synonyms(query, max_expansions=3):
    out = []
    seen = set()
    for token in _TOKEN.findall(query.lower()):
        out.append(token)
        seen.add(token)
    for token in list(seen):
        for synonym in SYNONYMS.get(token, [])[: int(max_expansions)]:
            if synonym not in out:
                out.append(synonym)
    return out


def split_subqueries(query):
    parts = re.split(r"\s+(?:and|or|\+|,)\s+|\s*;\s*", query, flags=re.I)
    return [part.strip() for part in parts if part.strip()] or [query]


def hyde_prompt(query, template=None):
    if template:
        return template.replace("{query}", query)
    return (
        "Write a short passage that directly answers the following query, "
        "using concrete details and terminology likely found in a source document.\n\n"
        f"Query: {query}\n\nPassage:"
    )


class QueryExpander:
    def __init__(self, synonyms=None, max_expansions=3):
        self.synonyms = {k: list(v) for k, v in (synonyms or SYNONYMS).items()}
        self.max_expansions = int(max_expansions)

    def expand(self, query):
        tokens = expand_synonyms(query, self.max_expansions)
        expanded_query = " ".join(tokens)
        return {
            "original": query,
            "expanded": expanded_query,
            "tokens": tokens,
            "subqueries": split_subqueries(query),
            "hyde_prompt": hyde_prompt(expanded_query),
        }

    def expand_terms(self, query):
        out = []
        for token in _TOKEN.findall(query.lower()):
            out.append(token)
            for synonym in self.synonyms.get(token, [])[: self.max_expansions]:
                if synonym not in out:
                    out.append(synonym)
        return out
