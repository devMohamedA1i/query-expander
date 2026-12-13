from rag_query_expander import QueryExpander, expand_synonyms, hyde_prompt, split_subqueries


def test_synonyms():
    expanded = expand_synonyms("fast db error", max_expansions=2)
    assert "quick" in expanded
    assert "database" in expanded
    assert "failure" in expanded


def test_subqueries_and_hyde():
    assert split_subqueries("sqlite wal and python fts") == ["sqlite wal", "python fts"]
    prompt = hyde_prompt("how to enable wal")
    assert "Passage:" in prompt


def test_expander():
    result = QueryExpander().expand("fix auth error")
    assert "authentication" in result["expanded"]
    assert result["subqueries"] == ["fix auth error"]
