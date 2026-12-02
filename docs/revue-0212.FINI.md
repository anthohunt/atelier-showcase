# Revue 02/12 — atelier-showcase : terminé

- Branche : https://github.com/anthohunt/atelier-showcase/tree/revue-0212 (rien fusionné dans `main`, aucun réglage GitHub modifié)
- CI verte : https://github.com/anthohunt/atelier-showcase/actions/runs/46906548325 (`.github/workflows/checks.yml`, tests `tests/test_showcase.py`, bibliothèque standard Python uniquement)
- Audit : `docs/audit-0212.md` (41 critiques). E-mails et identifiant Drive masqués dans l'audit lui-même.
- Note : les 4 commits « d'une autre session » signalés par l'auditeur (7803bd1, 92189f9, 8fa1d24, a4883f9) viennent de cette session-ci, poussés pendant que l'audit tournait.

## Ce qui a changé sur la branche

1. `docs/architecture.en.svg` : schéma traduit en anglais (même tracé, libellés en anglais), utilisé par le README anglais. `docs/architecture.svg` reste en français pour le README français et pour le site, qui l'affiche sous `docs_architecture.svg`.
2. README anglais et français réécrits : accroche centrée sur la session partagée, « dépôt vitrine, code privé » sous le titre, section Pourquoi (reprise du README d'origine 536d89a), Fonctionnement (tmux/ttyd expliqués, accès, données), Exploitation et limites (VPN, 20 h, quota partagé, téléphone), démo signalée comme fictive, URL canoniques du site, mention de droits. Aucun chiffre ajouté : aucun n'est prouvé dans le dépôt.
3. Typographie française : espaces fines insécables avant `; : ! ?`, espace insécable dans « 20 h ».
4. `.claude/settings.json` n'est plus suivi ; `.gitignore` (`.claude/`, `__pycache__/`) ; `.pyc` retiré.
5. Tests : liens et images locaux présents, structure EN/FR identique (titres, images, liens), bascule de langue, textes alternatifs, SVG valides et titrés, images < 1 Mo, typographie FR, absence d'e-mails, d'IP, de chemins locaux, de clés et du nom interdit dans les fichiers suivis.

## Suivi des critiques

| # | Critique (résumé) | Statut |
|---|---|---|
| A1 | Topics trop pauvres | à valider par Anthony (réglage proposé plus bas) |
| A2 | Aucune licence | fait en partie : mention « © Anthony Hunt, tous droits réservés » ; un fichier LICENSE (ex. CC BY 4.0) est à valider par Anthony |
| A3 | Issues et discussions fermées | à valider par Anthony (choix d'ouvrir un canal) |
| A4 | Ni tag ni release | à valider par Anthony (tag après fusion, geste plus bas) |
| A5 | Le « pourquoi » a disparu | fait (section Why / Pourquoi) |
| A6 | Accroche lisible comme un partage d'identifiants | fait en partie : l'accroche met la session partagée en avant ; le fait « un seul compte » reste, car il est vrai. À valider par Anthony : dire sous quelle offre tourne le compte (Team, Enterprise ou clé API) |
| A7 | Aucun résultat chiffré | non fait : aucun chiffre n'est prouvé dans ce dépôt ; les anciens (13/13, 734→549, 15 compétences) ont été retirés par Anthony et ne sont pas vérifiables ici |
| A8 | Aucun modèle de sécurité | fait en partie : lignes Accès et Données. Le mode de permissions de Claude Code et le stockage du jeton sont à valider par Anthony |
| A9 | Pas de section Limites | fait |
| A10 | « Code privé » en dernière ligne | fait (encadré sous le titre) |
| A11 | Assistant de réunion absent du README | à valider par Anthony : retiré en 1dcb65b, alors que le site dit qu'il « vit dans l'Atelier » ; choisir lequel des deux textes corriger |
| A12 | L'école n'est jamais nommée | à valider par Anthony (laissée anonyme par prudence) |
| A13 | Jargon (tmux, ttyd, titulaire) | fait (tmux et ttyd expliqués ; « account holder » dans le schéma anglais) |
| A14 | Anglais ambigu (« Its actions », « Cards ») | fait |
| A15 | Espaces insécables en français | fait (+ test) |
| A16 | Démo muette de 16 s, pas de vidéo complète | non fait : aucune vidéo complète publique disponible ; geste à faire plus bas |
| A17 | Démo et schéma en français sur le README anglais | fait pour le schéma ; démo : la version « anglaise » de la branche `refonte` n'a que des légendes en anglais, l'interface reste en français ; le README le dit désormais. La phrase d'excuse est retirée |
| A18 | Texte illisible dans l'animation | non fait : il faudrait une nouvelle capture de l'outil, qui est privé et derrière le VPN |
| A19 | Schéma sans API Anthropic ni VPN/auth | non fait : le flux vers Anthropic est écrit dans le texte (ligne Données) ; modifier le tracé est à valider par Anthony |
| A20 | Démo non signalée comme fictive | fait |
| A21 | Police non embarquée dans le SVG | non fait : la liste de polices de repli suffit, le rendu est vérifié ; convertir en tracés rendrait le SVG lourd et sans texte accessible |
| A22 | URL non canonique | fait (`/en/?p=atelier`) ; reste le champ homepage du dépôt, plus bas |
| A23 | `.claude/settings.json` public dans l'historique de `revue-0212` | fait en partie : fichier retiré et ignoré. Il reste dans l'historique de cette branche : supprimer la branche après fusion en squash (geste plus bas) |
| A24 | Captures « bypass permissions on » dans l'historique de main | non fait : réécrire l'historique de main est interdit ; à valider par Anthony |
| A25 | Trois identités de commit, adresse de l'école visible | non fait : historique de main ; activer « Keep my email address private » (geste plus bas) |
| A26 | Identifiant Drive dans l'historique | non fait (historique) ; geste : retirer le partage public du fichier Drive |
| A27 | Dépôt alourdi par d'anciens GIF | non fait : demande une réécriture de l'historique de main |
| A28 | `.pyc` commité | fait |
| A29 | Ni tests ni CI sur main | fait sur `revue-0212` ; arrive sur main à la fusion ; badge à ajouter après la fusion |
| A30 | Rien ne montre la qualité du code privé | non fait : le code est privé et absent de ce dépôt ; un extrait anonymisé est à valider par Anthony |
| A31 | Branches `refonte` et `revue-0212` divergentes | à valider par Anthony : `revue-0212` remplace `refonte` (schéma anglais en fichier séparé, ce qui garde intact le fichier que sert le site) ; supprimer `refonte` ensuite |
| A32 | Commit dupliqué sur `refonte` | à valider par Anthony (disparaît avec la suppression de `refonte`) |
| A33 | Messages de commit FR/EN mélangés | non fait sur l'historique ; tous les commits de cette revue sont en anglais |
| A34 | Commit à la troisième personne | non fait (historique de main) |
| A35 | Auteur « Anthony » sans nom | non fait : un `.mailmap` remettrait l'adresse de l'école dans l'arbre ; à valider par Anthony |
| A36 | og:image du site = image d'un autre projet | à valider par Anthony (production, geste plus bas) |
| A37 | Site et README ne parlent pas de la même chose | à valider par Anthony (lié à A11) |
| A38 | Le site reprend « Diagram labels are in French » | à valider par Anthony : la phrase n'est plus dans le README ; le site se mettra à jour après fusion et resynchronisation |
| A39 | Comparaison sshx : sécurité, essayer | fait en partie (Accès, Données) ; « essayer » impossible (outil privé) |
| A40 | Comparaison upterm : cas d'usage, démo longue | fait en partie (cas d'usage dans Pourquoi) ; démo longue : voir A16 |
| A41 | Comparaison claude-code : section données | fait (ligne Données) |

## Réglages GitHub proposés (non appliqués)

- Description : `A shared Claude Code session per team project, in the browser. Showcase: the code is private.`
- Site (homepage) : `https://ingevision.cloud/en/?p=atelier`
- Topics : `claude-code`, `ai-agents`, `collaboration`, `tmux`, `ttyd`, `nodejs`, `docker`, `self-hosted` (retirer `showcase`)

Commande, si Anthony valide :

```
gh api -X PATCH repos/anthohunt/atelier-showcase -f description='A shared Claude Code session per team project, in the browser. Showcase: the code is private.' -f homepage='https://ingevision.cloud/en/?p=atelier'
gh api -X PUT repos/anthohunt/atelier-showcase/topics -f 'names[]=claude-code' -f 'names[]=ai-agents' -f 'names[]=collaboration' -f 'names[]=tmux' -f 'names[]=ttyd' -f 'names[]=nodejs' -f 'names[]=docker' -f 'names[]=self-hosted'
```

## Gestes à valider par Anthony

1. Relire le diff (`main...revue-0212`), puis fusionner en squash. Le squash évite que `.claude/settings.json` (af83d48) arrive dans l'historique de main. Ensuite supprimer les branches `revue-0212` et `refonte`.
2. Après fusion : ajouter le badge `![checks](https://github.com/anthohunt/atelier-showcase/actions/workflows/checks.yml/badge.svg)` sous le titre, et poser un tag `v2026.12` « état au 02/12/2026 ».
3. GitHub, Settings > Emails : cocher « Keep my email address private » et « Block command line pushes that expose my email ».
4. Google Drive : retirer le partage public de la vidéo dont l'identifiant reste dans l'historique (A26).
5. ingevision.cloud, page Atelier : remplacer l'og:image (affiche de « La boucle ») par une image de l'Atelier, par exemple `docs_demo.webp.poster.webp` ; resynchroniser les textes et le schéma anglais après la fusion ; trancher la mention de l'assistant de réunion (A11, A37).
6. Si possible : publier la vidéo complète de la démo (1 min 23) sous `ingevision.cloud/clips/` et la lier sous l'animation (A16).
7. Trancher A6 : préciser sous quelle offre Anthropic tourne le compte unique.
