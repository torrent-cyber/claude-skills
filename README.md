# claude-skills

My Claude Code skills, in one place.

## Skills

| Skill | Source | Version | Upstream commit | What it is for |
|---|---|---|---|---|
| `impeccable` | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 4.13.16 | `1139187` | Design, critique, audit and polish any frontend (`/impeccable critique`, `polish`, `bolder`…). Ships 5 subagents and design-check hooks. |
| `design-taste-frontend` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 2.5.1 | `952435f` | Builds company websites and landing pages with a real-browser checker. |

## Use

**Inside this repository:** open it in Claude Code; the skills, agents and
Impeccable hooks in `.claude/` load automatically.

**Everywhere on a machine:** clone it and copy everything into `~/.claude`:

```bash
git clone https://github.com/torrent-cyber/claude-skills.git
cd claude-skills && ./install.sh --hooks
```

Leave out `--hooks` to skip Impeccable's automatic design checks.
After a `git pull`, run `./install.sh` again.

## Skills gallery

`gallery/` builds a searchable page of every installed skill, with
descriptions in Portuguese. Rebuild it with `python3 gallery/build.py`;
CLAUDE.md says how it is republished.

## Requirements

- Impeccable downloads its engine binary from GitHub on first use.
- Taste Skill needs Node 22+ and Chrome/Chromium (ffmpeg optional).

## Licenses

Each skill keeps its own license; see `licenses/`.
