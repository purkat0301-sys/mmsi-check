import json
from pathlib import Path
from mmsi_check.cli import main

EX = Path(__file__).resolve().parents[1] / "examples"


def test_code_ok(capsys):
    assert main(["code", "232123456"]) == 0
    out = capsys.readouterr().out
    assert "ok" in out and "ship" in out


def test_code_bad():
    assert main(["code", "200123456"]) == 1


def test_csv_clean():
    assert main(["csv", str(EX / "mmsi-clean.csv")]) == 0


def test_csv_messy(capsys):
    assert main(["csv", str(EX / "mmsi.csv"), "--format", "json"]) == 1
    data = json.loads(capsys.readouterr().out)
    reasons = {r["reason"] for r in data["results"] if not r["ok"]}
    assert "unknown-mid" in reasons
    assert "bad-length" in reasons


def test_missing():
    assert main(["csv", "/no/mmsi.csv"]) == 2
