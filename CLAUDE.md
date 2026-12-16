# claude-skills

This repository is the owner's single home for Claude Code skills. Every skill
they ask to install goes here, in `.claude/skills/<name>/`, committed and pushed
to `main` (no pull request), so it is available in every session and machine.

## Adding a skill

1. Find the skill's source repository and read its SKILL.md and install docs.
2. Copy the skill folder (as its official installer would lay it out) into
   `.claude/skills/<name>/`. Copy any subagents it ships into `.claude/agents/`.
   Do not commit downloaded binaries or caches.
3. Copy its LICENSE (and NOTICE, if any) into `licenses/<name>-LICENSE`.
4. Add a row to the table in README.md: name, source repo, version, commit.
5. Run `./install.sh` so the skill also works at user level in the current session.
6. Commit and push to `main`.

Hooks a skill needs go in `.claude/settings.json`, merged with the existing ones.

## Updating a skill

Replace its folder with the upstream version, update the README row, commit, push.
