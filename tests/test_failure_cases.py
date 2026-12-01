"""Validation tests for malformed multi-source extracts."""
import json
from pathlib import Path
import pytest
from etl import run_etl

def test_rejects_unknown_asset_without_creating_database(tmp_path:Path):
    a,u,db=tmp_path/"assets.csv",tmp_path/"usage.json",tmp_path/"integration.db"
    a.write_text("asset_id,asset_name,department\\na1,Computer,IT\\n")
    u.write_text(json.dumps([{"asset_id":"missing","usage_date":"2026-01-01","hours":2}]))
    with pytest.raises(ValueError,match="Unknown asset IDs"):
        run_etl(a,u,db)
    assert not db.exists()

def test_rejects_negative_usage_without_creating_database(tmp_path:Path):
    a,u,db=tmp_path/"assets.csv",tmp_path/"usage.json",tmp_path/"integration.db"
    a.write_text("asset_id,asset_name,department\\na1,Computer,IT\\n")
    u.write_text(json.dumps([{"asset_id":"a1","usage_date":"2026-01-01","hours":-1}]))
    with pytest.raises(ValueError,match="Negative usage"):
        run_etl(a,u,db)
    assert not db.exists()
