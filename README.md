**English** · [Français](README.fr.md)

# Atelier

**A Claude Code session per team project, shared in the browser.** Every member of a project opens the same session, the same working folder and the same conversation. All sessions run on one Claude account, so members need no Claude account of their own.

> Showcase repository. The tool's code and the team's projects are private; this page describes what runs.

![Two members, one on a computer and one on a phone, write to the same Claude session](docs/demo.webp)

*Demo project with fictional members: one on a computer, one on a phone, in the same session. The interface is in French.*

## Why

In a research and teaching team, not everyone has a coding agent installed, configured and connected to the right files. Atelier puts that agent in a browser. Colleagues use it to design course applications or to write change requests for an existing application.

## Using it

- **Shared session.** Every member of a project opens the same session and working folder.
- **Conversation view.** Each message shows its author's name and avatar. Claude's replies are formatted. Claude's actions fold into one line (`2 actions · index.html`) that expands on click. *Claude is working · editing index.html* appears live for every member.
- **Terminal.** Behind the `>_` button on a computer; not offered on a phone.
- **Home page.** Shows members and recent activity; projects are sorted by activity. A member with a single project lands directly in it.
- **Admin console.** Manages accounts and members; projects are arranged by drag and drop.

## How it works

![Atelier architecture: members go through the school VPN; the Node.js server, ttyd and tmux run one Claude Code session per project; a single Claude account runs every session](docs/architecture.en.svg)

- **One project, one session.** The Node.js server starts Claude Code in a `tmux` session placed in the project's folder. `tmux` keeps the session alive; `ttyd` shows its terminal in the browser on demand.
- **Conversation.** The server reads the session transcript and shows it to every member.
- **Access.** One rule: project member or administrator.
- **Data.** Project files and conversations stay on the school server; after an interruption, a session resumes where it stopped. Claude Code sends prompts and file contents to Anthropic to answer them.

## Deployment and limits

- **Hosting.** School server, reachable only through the school VPN. Docker, Node.js, `tmux`, `ttyd`.
- **Hours.** Stops daily at 20:00 Paris time, conversations kept; reopens on request.
- **Shared quota.** One account means one usage limit for the whole team.
- **Phone.** Conversation only; no terminal.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/en/?p=atelier) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

Text and images © Anthony Hunt, all rights reserved.
