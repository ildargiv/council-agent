# Council Agent

**Un relecteur multi-perspectives pour [OpenCode](https://opencode.ai) qui renvoie des constats vérifiables, pas des opinions.**

![License: MIT](https://img.shields.io/badge/license-MIT-f0b429) ![For OpenCode](https://img.shields.io/badge/for-OpenCode-67e8f9)

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md) · [Deutsch](README.de.md) · Français · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md)

**Site :** https://ildargiv.github.io/council-agent/

---

Council fait qu'un même agent regarde le même artefact à travers plusieurs lentilles incompatibles — avocat du diable, utilisateur débutant, utilisateur épuisé à 3 h du matin, utilisateur hostile, auditeur, ingénieur sécurité, juriste, ingénieur d'astreinte, mainteneur — et en tire un rapport priorisé.

La plupart des relectures donnent une seule voix, et une seule voix a des angles morts. Council fait passer l'artefact par des perspectives qui divergent par construction, puis rend chaque affirmation vérifiable : **emplacement, scénario, attendu vs réel, comment vérifier**. Il ne dit jamais simplement « ceci pourrait poser problème ».

## Pourquoi Council

- **Steelman d'abord.** La version la plus forte de votre intention est énoncée avant toute attaque, pour que la critique touche le réel, pas un homme de paille.
- **Preuve ou rien.** Chaque constat porte un emplacement, un scénario, l'attendu vs le réel et un moyen de le vérifier.
- **Le désaccord est une fonctionnalité.** Quand deux rôles veulent le contraire, Council ne les moyenne pas. Il transforme le conflit en décision avec un prix de chaque côté.
- **Il ne gagne pas.** Le but est la clarté pour celui qui doit décider, pas la plus longue liste de reproches.

## Comment se déroule un passage

1. **Passeport** — qu'est-ce que c'est, pour qui, que promet-il. Trois à cinq lignes.
2. **Steelman** — la version la plus forte de l'intention, avant toute attaque.
3. **Choix des rôles** — quelles lentilles conviennent à cet artefact, et pourquoi. Une ligne par rôle.
4. **Exécution** — chaque rôle rapporte : ce qu'il a vérifié, ce qu'il a trouvé, ce qu'il n'a pas pu.
5. **Contre-interrogatoire** — là où les rôles se contredisent, le conflit devient une décision avec un prix par option.
6. **Tri** — `Blockers` → `Should fix` → `Polish` → `Open questions`.
7. **Verdict** — une ligne, plus l'étape suivante.

## Les rôles

- **Antagonistes** — avocat du diable, steelman, red team, sceptique du « prouve-le ».
- **Utilisateurs** — débutant du premier jour, épuisé à 3 h, utilisateur hostile, utilisateur en situation de handicap, étranger culturel.
- **Lentilles professionnelles** — auditeur, ingénieur sécurité, juriste, astreinte, ingénieur charge, ingénieur du chaos, mainteneur deux ans après, archiviste.
- **Rôles produit** — celui qui paie, concurrent, journaliste de scandale, paranoïaque de la vie privée.

Council choisit 3 à 7 rôles adaptés à l'artefact. Un outil CLI n'a pas besoin des mêmes lentilles qu'un flux de paiement ou qu'un README public.

## Modes

| Mode | Ce qu'il fait |
|---|---|
| `quick` | 3 rôles, rapport court |
| `council` | par défaut : 5 à 7 rôles |
| `as <role>` | une lentille, en profondeur |
| `red team` | attaque uniquement |
| `steelman` | défense uniquement |

## Mode multi-cerveaux

`council-lead` peut répartir plusieurs instances de Council sur différents modèles et synthétiser ce qui revient. Chaque cerveau reçoit un axe pour que les rapports ne se réduisent pas à quatre copies de la même relecture :

| Cerveau | Axe |
|---|---|
| A | Red team — avocat du diable + attaque |
| B | Utilisateur — débutant, épuisé, hostile, accessibilité |
| C | Exploitation — auditeur, astreinte, mainteneur, chaos |
| D | Défense — steelman, juriste, concurrent, vie privée |

La valeur est dans la synthèse :

- **Consensus** (2+ cerveaux indépendants) → confiance élevée.
- **Constat d'un seul cerveau** → à vérifier avant de le croire.
- **Contradiction** → pas de moyenne. Elle devient une décision avec le prix de chaque option.

## Politique de modèles

`council-lead` classe les modèles par prix depuis le catalogue OpenCode à l'exécution, jamais de mémoire :

- **Modèles locaux** — gratuits, mais plus lents et plus faibles sur le contexte long. Idéaux pour des extraits courts et des brouillons.
- **Modèles cloud gratuits** — pour la largeur en parallèle sans facture.
- **Modèles payants** — uniquement avec accord explicite. Jamais dépensés par défaut.

## Rapport d'exemple

Relecture de : [`examples/buggy_invoice.py`](examples/buggy_invoice.py) en mode `quick`.

![Council relisant un petit script Python](docs/assets/terminal-demo.svg)

> **Verdict : needs work** — le chemin nominal s'exécute, mais une entrée vide, des remises malhonnêtes et des devises mélangées produisent de l'argent faux.
>
> **Bloquants :** `average_invoice([])` divise par zéro ; `apply_discount(data, 150)` produit des factures négatives ; USD et EUR sont additionnés comme une seule devise.

## Contenu du dépôt

```text
agents/
  council.md        # le cerveau relecteur (lecture seule)
  council-lead.md   # le chef : cartographie, choisit, lance, synthétise
docs/
  index.html        # la page d'accueil (GitHub Pages)
  assets/           # démo terminal
examples/
  buggy_invoice.py  # l'artefact de démo
```

## Installation

Copiez les agents dans l'un de ces répertoires :

```text
.opencode/agents/          # projet courant uniquement
~/.config/opencode/agents/ # global, tous les projets
```

OpenCode recharge les agents à chaud — aucun redémarrage nécessaire. Aucune dépendance, aucune compilation : juste des agents Markdown.

## Utilisation

- Sélectionnez `council-lead` comme agent principal de la session et demandez-lui de relire un projet.
- Ou lancez `council` comme sous-agent sur un artefact précis.
- Exemples : `Relis cette PR en council`, `Red team cette conception d'API`, `Relis ce document comme un juriste`.

## FAQ

**Council modifie-t-il mon code ?**
Non. Le relecteur tourne en lecture seule (`edit` est refusé par permissions). Il rapporte ; vous décidez.

**Que puis-je faire relire ?**
Code, diffs, documents, prompts, specs d'UI, schémas, jeux de données, README.

**Combien de rôles s'exécutent ?**
3 à 7 par passage, selon le mode et l'artefact.

**Mon code est-il envoyé quelque part ?**
Il tourne dans votre session OpenCode sur le modèle que vous avez configuré. Aucun service externe.

**Comment activer le mode multi-cerveaux ?**
Sélectionnez `council-lead`. Il propose une liste de modèles et d'axes, et demande avant de dépenser.

**Puis-je ajouter mes propres rôles ?**
Oui. Modifiez le catalogue des rôles dans `agents/council.md`.

## Limites

- C'est un relecteur, pas une suite de tests complète. Il peut lancer des vérifications sûres, mais ne remplace pas la CI.
- Les constats non vérifiables sont marqués **Not checked** au lieu d'être inventés.
- La qualité des personas dépend du modèle. Un modèle faible peut dériver vers le théâtre de personnages.
- Il ne prend pas les décisions produit à votre place. Il rend les compromis visibles.

## Licence

MIT. Voir [LICENSE](LICENSE).
