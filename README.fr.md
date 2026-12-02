[English](README.md) · **Français**

# Atelier

**Une session Claude Code par projet d'équipe, partagée dans le navigateur.** Tous les membres d'un projet ouvrent la même session, le même dossier de travail et la même conversation. Toutes les sessions tournent sur un seul compte Claude : les membres n'ont pas besoin de compte Claude.

> Dépôt vitrine. Le code de l'outil et les projets de l'équipe sont privés ; cette page décrit ce qui tourne.

![Deux membres, l'un sur ordinateur, l'autre sur téléphone, écrivent à la même session Claude](docs/demo.webp)

*Projet de démonstration, membres fictifs : l'un sur ordinateur, l'autre sur téléphone, dans la même session.*

## Pourquoi

Dans une équipe de recherche et d'enseignement, tout le monde n'a pas un agent de programmation installé, configuré et relié aux bons fichiers. L'Atelier met cet agent dans un navigateur. Des collègues s'en servent pour concevoir des applications de cours ou rédiger des demandes d'évolution sur une application existante.

## Utilisation

- **Session partagée.** Tous les membres d'un projet ouvrent la même session et le même dossier de travail.
- **Vue conversation.** Chaque message affiche le nom et l'avatar de son auteur. Les réponses de Claude sont mises en forme. Ses actions se replient en une ligne (`2 actions · index.html`) qui se déplie d'un clic. *Claude travaille · modifie index.html* s'affiche en direct chez tous les membres.
- **Terminal.** Derrière le bouton `>_` sur ordinateur ; absent sur téléphone.
- **Accueil.** Montre les membres et l'activité récente ; projets triés par activité. Un membre qui n'a qu'un projet arrive directement dedans.
- **Console d'administration.** Gère comptes et membres ; les projets se rangent par glisser-déposer.

## Fonctionnement

![Architecture de l'Atelier : les membres passent par le VPN de l'école ; le serveur Node.js, ttyd et tmux font tourner une session Claude Code par projet ; un seul compte Claude fait tourner toutes les sessions](docs/architecture.svg)

- **Un projet, une session.** Le serveur Node.js lance Claude Code dans une session `tmux` placée dans le dossier du projet. `tmux` garde la session en vie ; `ttyd` affiche son terminal dans le navigateur, à la demande.
- **Conversation.** Le serveur lit la transcription de la session et l'affiche à tous les membres.
- **Accès.** Une seule règle : membre du projet ou administrateur.
- **Données.** Fichiers et conversations restent sur le serveur de l'école ; après une coupure, la session reprend là où elle s'était arrêtée. Claude Code envoie les demandes et le contenu des fichiers à Anthropic pour y répondre.

## Exploitation et limites

- **Hébergement.** Serveur de l'école, accessible seulement par le VPN de l'école. Docker, Node.js, `tmux`, `ttyd`.
- **Horaires.** Arrêt chaque jour à 20 h (Paris), conversations conservées ; réouverture sur demande.
- **Quota partagé.** Un seul compte, donc une seule limite d'usage pour toute l'équipe.
- **Téléphone.** Conversation seulement ; pas de terminal.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/?p=atelier) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

Textes et images © Anthony Hunt, tous droits réservés.
