"""Tests for the simulation-only trading council."""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

import trading_council
from trading_council import load_market, run_council, _parse_decision


def test_council_runs_six_agents_in_sequence_and_never_enables_orders(project_root):
    market = load_market(project_root / "data" / "trading" / "sample_market.json")
    prompts = []

    def fake_agent(prompt, model):
        prompts.append(prompt)
        if "Arbitre" in prompt:
            return json.dumps(
                {
                    "paper_action": "hold",
                    "confidence": 0.4,
                    "rationale": "Les données synthétiques sont insuffisantes.",
                    "risk_flags": ["Données fictives"],
                }
            )
        return "Analyse prudente; les données ne permettent pas de prédire le marché."

    report = run_council(market, "test-model", fake_agent)

    assert len(report["debate"]) == 5
    assert len(prompts) == 6
    assert "Analyste de marché" in prompts[1]
    assert "contradicteur" in prompts[4].lower()
    assert report["mode"] == "simulation"
    assert report["orders_enabled"] is False
    assert report["decision"]["paper_action"] == "hold"


def test_load_market_rejects_non_synthetic_data(tmp_path):
    market_file = tmp_path / "market.json"
    market_file.write_text(
        json.dumps({"synthetic": False, "symbol": "BTC-USD", "candles": []}),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="synthetic=true"):
        load_market(market_file)


def test_load_market_rejects_inconsistent_candles(tmp_path):
    market_file = tmp_path / "market.json"
    market_file.write_text(
        json.dumps(
            {
                "synthetic": True,
                "symbol": "SIM-BTC-USD",
                "candles": [
                    {"open": 100, "high": 99, "low": 98, "close": 100, "volume": 1}
                ],
            }
        ),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="plus haut est incohérent"):
        load_market(market_file)


def test_query_ollama_never_pulls_a_missing_model(monkeypatch):
    commands = []

    def fake_run(command, **kwargs):
        commands.append(command)
        return trading_council.subprocess.CompletedProcess(
            command,
            0,
            stdout="NAME ID SIZE MODIFIED\nother-model:latest abc 1 GB 1 day ago\n",
            stderr="",
        )

    monkeypatch.setattr(trading_council.subprocess, "run", fake_run)

    with pytest.raises(RuntimeError, match="aucun téléchargement automatique"):
        trading_council.query_ollama("prompt", "missing-model")

    assert commands == [["ollama", "list"]]


@pytest.mark.parametrize(
    "response",
    [
        "Pas de JSON",
        '{"paper_action":"buy","confidence":1.5,"rationale":"Ok","risk_flags":[]}',
        '{"paper_action":"execute","confidence":0.5,"rationale":"Ok","risk_flags":[]}',
    ],
)
def test_parse_decision_rejects_invalid_or_unbounded_output(response):
    with pytest.raises(ValueError):
        _parse_decision(response)
