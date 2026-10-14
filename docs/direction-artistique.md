# Direction artistique

Design System : https://claude.ai/artifact/9rRWsECtm4b7c4XpKNyPcr  
Canevas des variantes : https://claude.ai/artifact/Ti1fhdGvi1y42jeP5exnPN  
Planche d'évolution : https://claude.ai/artifact/U4aTmr272nXC6MCjpP7SvJ

> Établie le 14/10/2026 à partir de l'objet réel : la **boîte à gants d'un laboratoire de confinement** (niveau P3) —
> caisson en inox brossé, vitre épaisse à tranche verte, deux ports à gants en néoprène, manomètre de dépression,
> voyants, bouton d'arrêt d'urgence, signalétique ISO 7010 (triangles jaunes, ronds bleus, carrés verts, ronds rouges),
> étiquettes de lot à la Dymo, et la **fiche de contrôle avant manipulation** pincée sur sa planchette. Pas de
> références photographiques fournies : l'objet est décrit de mémoire ci-dessous. Remplace l'assistant d'installation
> générique (quasi-noir `#0A0A0F`, violet `#8B5CF6`, Inter, emoji 🔐 🚀 🔄, cartes `rounded-lg` : moule « dashboard de
> dev sombre »).

## 1. Le principe : c'est une boîte à gants de laboratoire, pas un client de chat

Dark-GPT fait tourner un modèle de langage **non aligné** (Dolphin) sur la machine, **réseau coupé**, pour l'étudier
dans un cadre académique et le comparer aux modèles alignés. C'est exactement ce que fait un laboratoire avec un
spécimen dangereux : on ne le pose pas sur la paillasse, on le manipule **derrière une vitre, à travers des gants**,
dans une enceinte en dépression qu'on a contrôlée point par point avant d'ouvrir. L'app n'est pas « une interface de
chat sombre » : c'est le **poste de confinement** autour de la conversation.

Trois choses caractérisent la boîte à gants, et l'app doit les reprendre littéralement :

1. **On contrôle avant d'ouvrir.** Une fiche plastifiée liste les conditions (enceinte, alimentation, filtres,
   spécimen) ; chaque ligne est cochée au feutre avant la manipulation. Ici : système, Docker, Ollama, modèle.
2. **On manipule derrière la vitre.** La conversation (Open-WebUI) n'est jamais affichée « à nu » : elle est dans le
   **hublot** du caisson, cadre inox, joint noir, tranche de verre verte, reflet, ports à gants sous la vitre.
3. **La signalétique dit tout.** Jaune = danger (le spécimen non aligné), bleu = obligation (une action à faire),
   vert = condition sûre (confiné, en marche), rouge = arrêt / incident. Et un **arrêt d'urgence** toujours à portée.

La règle de contrôle : **si un écran ressemble à ChatGPT, à un thème de développeur violet néon (Dracula, Cyberpunk,
JetBrains Mono) ou à un assistant d'installation Windows générique, il est raté.**

## 2. Structure de page

| Élément | Traitement |
| --- | --- |
| Fond | Le **mur de la salle** en résine époxy vert-de-gris très sombre, éclairage de salle bas ; une lumière froide tombe de la rampe de la hotte (dégradé vertical léger) |
| Marges / grille | Le **caisson** est un bloc centré : bureau 2 colonnes (fiche de contrôle à gauche, caisson à droite) ; < 900 px une colonne |
| Titre | La **plaque gravée** inox du poste : « DARK-GPT » en capitales condensées gravées, sous-titre « Poste de confinement n° 1 · réseau coupé » |
| Bloc | Le **caisson inox brossé** (rayon 6 px, vis aux coins) ou la **fiche plastifiée** (blanc cassé, coins arrondis 10 px, pince métallique en haut) |
| Séparateur | Le **ruban de balisage** jaune/noir à 45° (6 px) ou une rangée de vis ; jamais un filet gris |
| Navigation | Il n'y en a pas : un seul parcours (contrôle → confinement → manipulation). Les commandes sont des **boutons de pupitre** |
| Console (iframe) | Le **hublot** : cadre inox 14 px, joint noir 4 px, tranche verte, reflet diagonal, deux **ports à gants** dans le bandeau inférieur |
| Fenêtre étroite (< 640 px) | La fiche passe au-dessus, le caisson dessous ; la console garde sa plaque de commande sur une ligne |

**Voix.** Le poste parle comme un protocole de laboratoire : impératif, bref, français. « Contrôle avant
manipulation », « Enceinte » (le système), « Alimentation » (Docker), « Moteur » (Ollama), « Spécimen » (le modèle),
« Prélever » (télécharger un modèle), « Installer », « Mettre sous confinement » (démarrer), « Arrêt d'urgence »
(arrêter les services), « Fiche d'incident » (erreur), « Classer » / « Recommencer ». Noms de modèles, versions et
messages bruts du moteur restent tels quels, en police d'étiquette.

## 3. Couleurs

### 3.1 Sémantique verrouillée (ISO 7010)

| Couleur | Sens | Origine dans le sujet |
| --- | --- | --- |
| Jaune danger `#F2C200` (+ noir `#151515`) | **le spécimen et le risque** : modèle non aligné, attention, en cours | triangle « danger » et ruban de balisage |
| Bleu obligation `#1F5FAD` | **une action obligatoire** : installer, prélever, mettre sous confinement | rond bleu « obligation » ISO 7010 |
| Vert sécurité `#1E9E5A` (texte `#47C47F`) | **condition sûre** : contrôle coché, service sain, confiné | carré vert « condition de sécurité » |
| Rouge arrêt `#D3231C` (texte `#FF6A5E`) | **arrêt, incident** : arrêt d'urgence, erreur, service en panne | champignon d'arrêt d'urgence, rond rouge |
| Inox `#C3C8C9` → `#5E6669` | **l'enceinte** : tout ce qui est structure, plaque, cadre | caisson en inox brossé |
| Tranche de verre `#7FB8A6` | **la vitre** : ce qui sépare de la conversation | la tranche verte du verre feuilleté |
| Fiche `#ECEDE6` / encre `#1B2226` | **le protocole** : ce qu'on lit et coche | la fiche plastifiée et le feutre |

Dans tout contexte d'état, ces teintes ne veulent dire que ça. Aucun violet, aucun dégradé décoratif.

### 3.2 Tokens

```css
:root {
  /* salle */
  --salle: #121917; --salle-haut: #1B2522; --salle-mur: #18211E; --carrelage: #22302C;
  --texte: #E3EAE6; --texte-doux: #A3B4AE; --texte-faible: #7D8F89;
  /* inox (caisson, plaques) */
  --inox-clair: #DDE1E1; --inox: #C3C8C9; --inox-moyen: #9AA2A4; --inox-sombre: #5E6669; --inox-encre: #1A1F21;
  /* vitre */
  --vitre-tranche: #7FB8A6; --vitre-reflet: rgba(255,255,255,.14); --joint: #0B0E0D;
  /* fiche */
  --fiche: #ECEDE6; --fiche-ligne: #C9CDC4; --encre: #1B2226; --feutre: #0F7A43;
  /* ISO 7010, cf. §3.1 */
  --danger: #F2C200; --danger-encre: #151515; --obligation: #1F5FAD; --obligation-clair: #2C74CC;
  --surete: #1E9E5A; --surete-texte: #47C47F; --arret: #D3231C; --arret-texte: #FF6A5E;
}
```

Sombre unique : la salle de confinement est dans la pénombre, seul le caisson est éclairé. Plafonds : lueur des
voyants alpha 0,35 → 0,7, rayon ≤ 10 px ; reflet de vitre alpha ≤ 0,18 ; texte ≥ 4,5:1 (texte clair sur salle 14,6:1,
encre sur fiche 13,7:1, encre sur inox 9,9:1, blanc sur bleu obligation 6,4:1, noir sur jaune 10,9:1).

### 3.3 Palette fermée

Aucune : l'utilisateur ne choisit pas de couleur.

## 4. Typographie

| Rôle | Police | Pourquoi celle-ci pour ce sujet |
| --- | --- | --- |
| Plaques, titres, boutons de pupitre | **Barlow Condensed** 600–700, capitales, interlettrage 0,06 em | dessinée d'après la signalétique routière et industrielle : la gravure des plaques et les pictogrammes de sécurité |
| Corps, fiche de contrôle | **Barlow** 400–600 | même famille, lisible en petit comme une notice de protocole |
| Étiquettes de lot, versions, mesures | **Overpass Mono** 500–600 | dérivée de Highway Gothic (signalétique), sert les étiquettes Dymo et les valeurs de manomètre |

Embarquées via `@fontsource` (l'app tourne hors ligne, réseau coupé) : aucun appel à Google Fonts depuis l'app.

## 5. Composants signature

| Composant | Ce qu'il reproduit | Piste technique |
| --- | --- | --- |
| `Plaque` | plaque gravée inox avec 4 vis, nom du poste | dégradé brossé (linear-gradient répété), texte en creux (text-shadow clair dessous / sombre dessus) |
| `FicheControle` | fiche plastifiée sur planchette, lignes numérotées, cases cochées au feutre | carte claire, pince SVG, case + coche SVG tracée (stroke-dashoffset) |
| `Pictogramme` | panneaux ISO 7010 (triangle danger, rond bleu, carré vert, rond rouge) | SVG maison, jamais un set d'icônes générique |
| `Voyant` | voyant de pupitre encastré (vert, jaune, rouge, éteint) | rond, bague inox, lueur box-shadow plafonnée |
| `Manometre` | manomètre de dépression (Pa) : services sains = aiguille dans la zone verte | SVG cadran, aiguille en rotate, légère vibration |
| `Flacon` | étiquette de lot d'un spécimen (nom, taille, RAM, « recommandé ») | radio stylé en étiquette Dymo + bouchon, remplace la liste déroulante |
| `RubanBalisage` | ruban jaune/noir : séparateur et barre de progression | repeating-linear-gradient 45°, défilement en translate |
| `Hublot` | la vitre du caisson autour de la console Open-WebUI, ports à gants | cadre inox + joint + tranche verte + reflet en pseudo-élément |
| `ArretUrgence` | champignon rouge sur socle jaune | bouton rond, relief radial, enfoncement au clic |
| `Sas` | les deux portes du sas qui s'ouvrent (chargement) | deux panneaux en translateX, ruban sur les chants |
| `FicheIncident` | fiche d'incident rouge (erreur) | fiche claire, bandeau rouge, rond rouge ISO, champs pré-imprimés |

Code : `src/poste/` (composants Svelte) et `src/styles/poste/` (tokens + matières). L'écran de contrôle suit la
variante B du canevas, « Le caisson monumental » : la façade (`Controle`) porte la fiche, la chambre (`Chambre`) et
le pupitre du bas (`Pupitre` : ports à gants, manomètre, poussoir dans son socle).

## 6. Effets et mouvement (au maximum, dans la matière du sujet)

| Effet | Lien avec l'objet réel | Recette | Où |
| --- | --- | --- | --- |
| Ouverture du sas | les portes du sas s'écartent quand le contrôle est fini | `transform: translateX(±100%)` 900 ms `cubic-bezier(.7,0,.2,1)` | entrée de la fiche et du caisson |
| Coche au feutre | on coche la fiche à la main | `stroke-dashoffset` 100 → 0, 420 ms ease-out, décalé de 120 ms par ligne | fiche de contrôle |
| Ruban qui défile | le ruban de balisage pendant une opération en cours | `background-position`/`translateX` 1,2 s linéaire infini | barres de progression, installation, prélèvement |
| Aiguille du manomètre | la pompe crée la dépression, l'aiguille tremble | rotation vers la valeur 1,2 s `cubic-bezier(.3,1.4,.5,1)` puis ±1,2° 140 ms en boucle | manomètre (plaque, sas) |
| Voyant qui respire | voyant de service sous tension | opacité de la lueur 0,35 ↔ 0,7, 2,4 s ease-in-out | voyants de la console |
| Gyrophare | l'opération en cours est signalée | rotation d'un faisceau conique jaune 1,6 s linéaire | pendant installation / prélèvement |
| Reflet de vitre | la lumière glisse sur le verre épais | pseudo-élément `translateX` 6 s ease-in-out une fois à l'ouverture | hublot |
| Flux laminaire | l'air descend dans la hotte | fines lignes verticales `translateY` 3 s linéaire, alpha 0,06 | haut du hublot |
| Enfoncement des boutons de pupitre | bouton mécanique | `translateY(2px)` + ombre réduite, 80 ms | tous les boutons |
| Arrêt d'urgence | on frappe le champignon | `scale(.94)` 90 ms + anneau rouge qui s'étend 400 ms | console |

Tout est coupé sous `prefers-reduced-motion` (états finaux affichés directement) ; la page est complète au repos ;
on n'anime que `transform`, `opacity`, `filter`, `background-position`.

## 7. Illustrations et icônes

Pictogrammes **ISO 7010 dessinés pour le projet** : triangle jaune bordé noir (danger : la bulle de dialogue barrée
d'un éclair = « spécimen non aligné »), rond bleu (obligation : flèche vers le bas pour prélever, main gantée pour
manipuler), carré vert (condition sûre : coche), rond rouge (arrêt). Motif récurrent : le **ruban de balisage**, les
**vis** de plaque, la **tranche verte** de la vitre. Aucun emoji, aucun set Lucide / Material.

## 8. Ce qu'il ne faut pas faire

- Afficher la conversation sans hublot (iframe plein écran sans cadre).
- Un bouton d'action violet, ou n'importe quelle couleur hors §3.1 ; le jaune pour autre chose que le danger / l'en-cours.
- Des emoji (🔐 🚀 🔄 ⭐) comme icônes ; un spinner rond générique ; une barre de progression arrondie unie.
- Inter, Roboto, JetBrains Mono ; une police déclarée sans fichier ; Google Fonts chargé par l'app.
- Un catalogue de thèmes (Dracula, Nord, Cyberpunk), un mode clair « pour faire joli ».
- Glassmorphism, néon, dégradé violet→bleu, carte à liseré gauche, cartes `rounded-lg` toutes identiques.
- Du sensationnalisme « hacker » (tête de mort, code vert qui pleut, rouge sang) : c'est un laboratoire, pas un film.
- Recopier un autre projet de Killian (compteur électrique de claude-dashboard, moule maison 2026).
