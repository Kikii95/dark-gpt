# Conseil crypto expérimental

## Périmètre de cette première base

Le conseil contient six rôles exécutés par le modèle Ollama local : analyste de marché,
analyste technique, analyste momentum, contradicteur, responsable du risque et arbitre.
Les cinq analystes interviennent à tour de rôle et reçoivent les avis déjà formulés; le
dernier rôle synthétise le débat en une décision de simulation.

Le prototype démarre avec `data/trading/sample_market.json`, un jeu de bougies inventé
et explicitement marqué `synthetic: true`. Il ne se connecte ni à une plateforme
d'échange, ni à une API de marché, ni à un compte financier. Il ne contient aucun
adaptateur d'ordre ni stockage de clés d'API. `orders_enabled` reste toujours `false`.

## Lancer

Prérequis : Python 3.11+ et Ollama installé localement avec le modèle choisi.

```bash
python scripts/trading_council.py
python scripts/trading_council.py --model dolphin-llama3:8b --output results/trading/simulation.json
```

Le script affiche ou enregistre un rapport JSON. Il vérifie que le modèle est déjà
installé, désactive le mode cloud d'Ollama et ignore une éventuelle variable
`OLLAMA_HOST` pour éviter de diriger les requêtes vers un service distant. Il ne tire
aucune donnée de marché en ligne.

Un échec Ollama, une bougie invalide ou une réponse d'arbitre qui ne respecte pas le
schéma arrête l'exécution avec une erreur visible; aucune décision implicite n'est
substituée.

## Limites et prochaines étapes

- Les valeurs d'exemple ne décrivent pas le marché réel et ne permettent pas de mesurer
  la performance d'une stratégie.
- Les agents utilisent le même modèle local et ne sont donc pas des sources
  indépendantes; le débat peut répéter des erreurs ou produire des arguments plausibles
  mais faux.
- Une décision `buy` ou `sell` est seulement une opinion simulée, sans quantité ni
  passage d'ordre. Elle ne constitue pas un conseil financier.
- Avant d'envisager un flux de prix réel, il faudra préciser la provenance et la
  fraîcheur des données, concevoir un backtest incluant frais et glissement, mesurer
  les pertes potentielles et faire valider les garde-fous. L'exécution réelle n'est pas
  incluse dans cette base.
