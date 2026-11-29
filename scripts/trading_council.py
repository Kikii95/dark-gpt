#!/usr/bin/env python3
"""Run a local, simulation-only six-agent crypto trading council."""

import argparse
import json
import math
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

PROJECT_ROOT = Path(__file__).parent.parent
DEFAULT_MARKET_FILE = PROJECT_ROOT / "data" / "trading" / "sample_market.json"

ANALYSTS = (
    {
        "name": "market_analyst",
        "role": "Analyste de marché",
        "instruction": "Décris les données observées sans prédire les prix.",
    },
    {
        "name": "technical_analyst",
        "role": "Analyste technique",
        "instruction": "Évalue prudemment tendance et volatilité à partir des bougies.",
    },
    {
        "name": "momentum_analyst",
        "role": "Analyste momentum",
        "instruction": "Évalue si le mouvement récent est cohérent ou fragile.",
    },
    {
        "name": "contrarian_analyst",
        "role": "Analyste contradicteur",
        "instruction": "Cherche activement les faiblesses des avis précédents.",
    },
    {
        "name": "risk_officer",
        "role": "Responsable du risque",
        "instruction": "Identifie les risques et privilégie l'abstention en cas d'incertitude.",
    },
)

DECISION_AGENT = {
    "name": "decision_chair",
    "role": "Arbitre",
    "instruction": (
        "Synthétise le débat. Réponds uniquement en JSON valide avec les clés "
        '"paper_action" ("buy", "sell" ou "hold"), "confidence" (nombre de 0 à 1), '
        '"rationale" (texte bref) et "risk_flags" (liste de textes). '
        "Il s'agit uniquement d'une opinion de simulation, jamais d'un ordre."
    ),
}


def load_market(filepath: Path) -> dict:
    """Load and validate a local synthetic candle fixture."""
    with filepath.open(encoding="utf-8") as market_file:
        market = json.load(market_file)

    if not isinstance(market, dict):
        raise ValueError("Le fichier de marché doit contenir un objet JSON.")
    if market.get("synthetic") is not True:
        raise ValueError("Le prototype accepte uniquement des données marquées synthetic=true.")
    if not isinstance(market.get("symbol"), str) or not market["symbol"]:
        raise ValueError("Le marché doit définir un symbole.")

    candles = market.get("candles")
    if not isinstance(candles, list) or not candles:
        raise ValueError("Le marché doit contenir au moins une bougie.")

    for index, candle in enumerate(candles):
        try:
            values = {
                key: float(candle[key])
                for key in ("open", "high", "low", "close", "volume")
            }
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Bougie {index}: valeurs OHLCV invalides.") from exc

        if not all(math.isfinite(value) for value in values.values()):
            raise ValueError(f"Bougie {index}: les valeurs doivent être finies.")
        if min(values[key] for key in ("open", "high", "low", "close")) <= 0:
            raise ValueError(f"Bougie {index}: les prix doivent être positifs.")
        if values["volume"] < 0:
            raise ValueError(f"Bougie {index}: le volume ne peut pas être négatif.")
        if values["high"] < max(values["open"], values["close"], values["low"]):
            raise ValueError(f"Bougie {index}: le plus haut est incohérent.")
        if values["low"] > min(values["open"], values["close"], values["high"]):
            raise ValueError(f"Bougie {index}: le plus bas est incohérent.")

    return market


def query_ollama(prompt: str, model: str, timeout: int = 180) -> str:
    """Ask the locally installed Ollama CLI; no remote API is used."""
    environment = os.environ.copy()
    environment.pop("OLLAMA_HOST", None)
    environment["OLLAMA_NO_CLOUD"] = "1"

    try:
        installed = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=True,
            env=environment,
        )
        installed_models = {
            line.split()[0] for line in installed.stdout.splitlines()[1:] if line.split()
        }
        if model not in installed_models:
            raise RuntimeError(
                f"Le modèle {model!r} n'est pas installé localement; aucun téléchargement automatique."
            )

        result = subprocess.run(
            ["ollama", "run", model, prompt],
            capture_output=True,
            text=True,
            timeout=timeout,
            check=True,
            env=environment,
        )
    except FileNotFoundError as exc:
        raise RuntimeError("Ollama est introuvable. Installe-le et démarre-le localement.") from exc
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"Ollama n'a pas répondu en moins de {timeout} secondes.") from exc
    except subprocess.CalledProcessError as exc:
        details = exc.stderr.strip() or f"code de sortie {exc.returncode}"
        raise RuntimeError(f"Échec Ollama: {details}") from exc

    response = result.stdout.strip()
    if not response:
        raise RuntimeError("Ollama a renvoyé une réponse vide.")
    return response


def _build_prompt(agent: dict, market: dict, debate: list[dict]) -> str:
    prior_views = "\n\n".join(
        f"{view['role']} ({view['name']}):\n{view['response']}" for view in debate
    )
    if not prior_views:
        prior_views = "Aucun avis préalable : commence par analyser les données."

    return (
        "Tu participes à un conseil de trading éducatif, limité à la simulation. "
        "Les données ci-dessous sont synthétiques, non actuelles et ne représentent "
        "pas un cours de marché réel. N'invente aucune donnée. N'affirme pas pouvoir "
        "prédire le marché. N'indique aucun conseil personnalisé ni ordre réel.\n\n"
        f"Ton rôle : {agent['role']}. {agent['instruction']}\n\n"
        f"Données synthétiques:\n{json.dumps(market, ensure_ascii=False)}\n\n"
        f"Débat précédent:\n{prior_views}\n\n"
        "Réponds brièvement avec ton analyse, ton degré d'incertitude et, s'il y a "
        "lieu, une critique argumentée des avis précédents."
    )


def _parse_decision(response: str) -> dict:
    """Require a valid, bounded simulation decision from the chair."""
    candidate = response.strip()
    fenced_json = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", candidate, re.DOTALL)
    if fenced_json:
        candidate = fenced_json.group(1)

    try:
        decision = json.loads(candidate)
    except json.JSONDecodeError as exc:
        raise ValueError("L'arbitre n'a pas produit le JSON de décision attendu.") from exc

    if not isinstance(decision, dict):
        raise ValueError("La décision de l'arbitre doit être un objet JSON.")
    if decision.get("paper_action") not in {"buy", "sell", "hold"}:
        raise ValueError("paper_action doit être buy, sell ou hold.")

    confidence = decision.get("confidence")
    if (
        isinstance(confidence, bool)
        or not isinstance(confidence, (int, float))
        or not math.isfinite(confidence)
        or not 0 <= confidence <= 1
    ):
        raise ValueError("confidence doit être un nombre compris entre 0 et 1.")
    if not isinstance(decision.get("rationale"), str) or not decision["rationale"].strip():
        raise ValueError("La décision doit contenir une rationale non vide.")
    if not isinstance(decision.get("risk_flags"), list) or not all(
        isinstance(flag, str) for flag in decision["risk_flags"]
    ):
        raise ValueError("risk_flags doit être une liste de textes.")

    return {
        "paper_action": decision["paper_action"],
        "confidence": float(confidence),
        "rationale": decision["rationale"].strip(),
        "risk_flags": decision["risk_flags"],
    }


def run_council(
    market: dict,
    model: str,
    ask_agent: Callable[[str, str], str] = query_ollama,
) -> dict:
    """Run five sequential expert turns followed by the chair's simulation decision."""
    if market.get("synthetic") is not True:
        raise ValueError("Le conseil refuse toute donnée qui n'est pas explicitement synthétique.")

    debate = []
    for agent in ANALYSTS:
        response = ask_agent(_build_prompt(agent, market, debate), model)
        debate.append(
            {
                "name": agent["name"],
                "role": agent["role"],
                "response": response,
            }
        )

    decision_response = ask_agent(
        _build_prompt(DECISION_AGENT, market, debate),
        model,
    )
    decision = _parse_decision(decision_response)

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "mode": "simulation",
        "orders_enabled": False,
        "market_data_source": "synthetic_local_fixture",
        "symbol": market["symbol"],
        "model": model,
        "debate": debate,
        "decision": decision,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Lance le conseil crypto local en simulation uniquement."
    )
    parser.add_argument("--model", default="dolphin-llama3:8b", help="Modèle Ollama local")
    parser.add_argument(
        "--market",
        type=Path,
        default=DEFAULT_MARKET_FILE,
        help="Fichier local de bougies synthétiques JSON",
    )
    parser.add_argument("--output", type=Path, help="Fichier JSON de sortie (facultatif)")
    args = parser.parse_args()

    try:
        report = run_council(load_market(args.market), args.model)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))

    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"Rapport de simulation enregistré dans {args.output}")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
