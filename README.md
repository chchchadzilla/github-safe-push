# GitHub Safe Push

<p align="center">
  <img src="assets/banner.png" alt="GITHUB SAFE PUSH — leak-proof remotes, ignored secrets, professional ship" width="100%">
</p>

<p align="center">
  <img alt="Version 0.2.1" src="https://img.shields.io/badge/version-0.2.1-111827?style=flat-square">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-0f172a?style=flat-square">
  <img alt="Hermes skill" src="https://img.shields.io/badge/hermes-skill-c9a227?style=flat-square">
  <img alt="Platforms" src="https://img.shields.io/badge/os-Windows%20%7C%20macOS%20%7C%20Linux-555?style=flat-square">
  <a href="https://github.com/chchchadzilla/github-safe-push/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/chchchadzilla/github-safe-push?style=flat-square"></a>
</p>

<p align="center">
  <strong>⭐ Star this repo</strong> if it saves you a leaked token or a sloppy first push.<br>
  <a href="https://www.buymeacoffee.com/chadpkeith">Buy me a coffee</a>
</p>

A Hermes Agent skill that ships code the way a product should ship.

It keeps `.env`, `local.env`, API keys, and tokens **off git**. It refuses a push that would leak them. It also refuses a “done” that is only a dump of files — every new skill, plugin, or program gets a banner, an idiot-proof README (Windows + macOS + Linux), semver, Discussions, and a real GitHub release.

Authored by Chad Keith.

## What this is

Hermes skills are markdown playbooks the agent loads with `skill_view`. This one is the playbook for **publishing**.

Use it when:

- something new exists only on a hard drive
- a repo is about to get its first `git push`
- a README still has a home-folder path or a session recap in it

It is not a GitHub login helper. For tokens and `gh auth`, use a GitHub auth guide. For pull requests, use a PR workflow guide.

## Requirements

- [Git](https://git-scm.com/downloads)
- A GitHub account that can create repositories
- Optional: [Hermes Agent](https://hermes-agent.nousresearch.com/) if this will run as a skill
- Optional: a GitHub personal access token with `repo` scope (classic) or Contents + Metadata + Administration (fine-grained, needed to flip Discussions)

No Python package to install. The skill is `SKILL.md`.

## Install

### Option A — use it as a Hermes skill

**Windows (PowerShell):**

```powershell
git clone https://github.com/chchchadzilla/github-safe-push.git
New-Item -ItemType Junction -Path "$env:LOCALAPPDATA\hermes\skills\github\github-safe-push" -Target (Resolve-Path .\github-safe-push)
```

Or copy the folder:

```powershell
Copy-Item -Recurse .\github-safe-push "$env:LOCALAPPDATA\hermes\skills\github\github-safe-push"
```

**macOS / Linux:**

```bash
git clone https://github.com/chchchadzilla/github-safe-push.git
mkdir -p "${HERMES_HOME:-$HOME/.hermes}/skills/github"
ln -s "$(pwd)/github-safe-push" "${HERMES_HOME:-$HOME/.hermes}/skills/github/github-safe-push"
```

Start a **new** Hermes session. Skills load at process start.

Then, in chat: ask Hermes to load `github-safe-push` (or just say “publish this”). The agent should call `skill_view` on this skill before it pushes.

### Option B — use the checklist by hand

Clone the repo and follow **Use** below. No Hermes required.

```bash
git clone https://github.com/chchchadzilla/github-safe-push.git
cd github-safe-push
```

## Use

### 1. Ignore secrets before anything is committed

Copy the ignore rules into the project (or start from this repo’s `.gitignore`).

Confirm Git will refuse the dangerous files:

**Windows (Git Bash or PowerShell):**

```bash
git check-ignore -v .env local.env .env.local
```

**macOS / Linux:**

```bash
git check-ignore -v .env local.env .env.local
```

Expected: each file prints as ignored. If Git says nothing, fix `.gitignore` **before** `git add`.

Copy `.env.example` to `.env` for real keys. Never commit `.env`.

### 2. Put Chad Keith on the commits

```bash
git config user.name "Chad Keith"
git config user.email "chad@conversatrait.com"
```

That is local to this repo unless `--global` is added on purpose.

### 3. Scan, then commit

Do not add `.env`, `local.env`, `*.pem`, or SSH private keys.

```bash
git status
git add README.md SKILL.md LICENSE package.json VERSION CHANGELOG.md .gitignore .env.example assets .github
git status
git commit -m "chore: ship v0.2.0"
```

If a token-shaped string is in a tracked file, stop. Unstage. Rotate the key if it was exposed.

### 4. Remote with no password in the URL

Good:

```text
https://github.com/<owner>/github-safe-push.git
git@github.com:<owner>/github-safe-push.git
```

Bad (never):

```text
https://username:<TOKEN>@github.com/<owner>/github-safe-push.git
```

```bash
git remote add origin https://github.com/<owner>/github-safe-push.git
git push -u origin HEAD
```

Prefer `gh` if it is logged in. Otherwise use a one-shot askpass. Do not run `git remote set-url` with a token inside it.

### 5. Make the GitHub page look finished

On the new repo:

- Issues: on
- Discussions: on
- Wiki: off unless the project actually needs one
- Topics: `hermes-agent`, `hermes-skill`, `git`, `github`, `secrets`, `security`
- Description: one sentence, same promise as the banner
- Release: tag `v0.2.1` (or whatever `VERSION` says)

## What every new project must include

This skill treats a ship as incomplete until all of these exist:

| Piece | Why |
| --- | --- |
| `.gitignore` that covers env + keys | So Git cannot see secrets |
| `.env.example` with empty placeholders | So other people know the knobs |
| MIT LICENSE, author Chad Keith | Legal + credit |
| `package.json` + `VERSION` (semver) | Version is not a vibe |
| `CHANGELOG.md` | What changed, dated |
| `assets/banner.png` | The repo looks like a product |
| README with Win / macOS / Linux | Non-technical people can install it |
| Star CTA at top and bottom | Discoverability |
| [Buy me a coffee](https://www.buymeacoffee.com/chadpkeith) at top and bottom | Support |
| `.github/FUNDING.yml` | GitHub’s sponsor button |
| Discussions + a `v*` release | Community + a real package |

## Versioning

[Semantic Versioning](https://semver.org/):

- **MAJOR** — breaking change
- **MINOR** — new capability, old steps still work
- **PATCH** — fix, wording, ignore-list hole

This repo is **0.2.1**. The `0.x` line may still move. Tag every published version as `vMAJOR.MINOR.PATCH`.

## Config

Optional env (repo `.env` or `$HERMES_HOME/.env`). Copy from `.env.example`.

| Variable | Required | Meaning |
| --- | --- | --- |
| `GITHUB_TOKEN` | for API create / push without `gh` | Never commit this |
| `GITHUB_USERNAME` | for constructing the remote | Placeholder in examples |
| `GITHUB_REPO` | defaults to the project name | Remote repo name |

## Troubleshooting

| What you see | What to do |
| --- | --- |
| `git push` asks for a password | GitHub rejected passwords. Use a PAT or `gh auth login`. |
| `remote: Permission denied` | Token lacks `repo` (or Contents) on that repository. |
| Discussions toggle is missing | Fine-grained token needs Administration. Or flip it in the GitHub UI: Settings → General → Features. |
| Hermes does not see the skill | New session. Confirm the folder is under `$HERMES_HOME/skills/`. |
| A home path landed in the README | That is a failed ship. Rewrite with `$HERMES_HOME` / `%LOCALAPPDATA%` / `/path/to/clone`. |

## Limits

- Does not log in to GitHub for you
- Does not guarantee the model obeys the skill
- Does not store or print tokens
- Does not replace judgment when a file *looks* secret but is a fake example — when unsure, leave it out

## License

MIT. See `LICENSE`.

Authored by Chad Keith.

---

<p align="center">
  <strong>⭐ <a href="https://github.com/chchchadzilla/github-safe-push">Star github-safe-push</a></strong><br>
  <a href="https://www.buymeacoffee.com/chadpkeith">Buy me a coffee</a>
</p>
