"""Regression checks for the MCP launcher's project and read-only boundaries."""

import sqlite3

import pytest
import scholar_rag


def test_missing_corpus_is_not_created(tmp_path, monkeypatch):
    monkeypatch.setattr(scholar_rag, "ROOT", tmp_path)
    with pytest.raises(sqlite3.OperationalError):
        scholar_rag.read_only_connection()
    assert not (tmp_path / ".scholar-rag").exists()


def test_existing_corpus_is_read_only(tmp_path, monkeypatch):
    monkeypatch.setattr(scholar_rag, "ROOT", tmp_path)
    directory = tmp_path / ".scholar-rag"
    directory.mkdir()
    with sqlite3.connect(directory / "corpus.sqlite") as connection:
        connection.execute("CREATE TABLE fixture (value INTEGER)")
        connection.execute("INSERT INTO fixture VALUES (1)")
    connection = scholar_rag.read_only_connection()
    try:
        assert connection.execute("SELECT value FROM fixture").fetchone()[0] == 1
        with pytest.raises(sqlite3.OperationalError, match="readonly"):
            connection.execute("INSERT INTO fixture VALUES (2)")
    finally:
        connection.close()


def test_missing_index_reports_recoverable_error(tmp_path, monkeypatch):
    monkeypatch.setattr(scholar_rag, "ROOT", tmp_path)
    with pytest.raises(ValueError, match="Project index unavailable"):
        scholar_rag.open_project_index()
    assert not (tmp_path / ".scholar-rag").exists()


def test_engine_pins_both_stores_to_project(tmp_path, monkeypatch):
    import os

    monkeypatch.setattr(scholar_rag, "ROOT", tmp_path)
    monkeypatch.setenv("SCHOLAR_RAG_DIR", "/unrelated/corpus")
    monkeypatch.setenv("SCHOLAR_KNOWLEDGE_DIR", "/unrelated/knowledge")
    scholar_rag.prepare_engine()
    assert os.environ["SCHOLAR_RAG_DIR"] == str(tmp_path / ".scholar-rag")
    assert os.environ["SCHOLAR_KNOWLEDGE_DIR"] == str(tmp_path / ".scholar-knowledge")
