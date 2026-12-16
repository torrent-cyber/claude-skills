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
6. Update the skills gallery (see below).
7. Commit and push to `main`.

Hooks a skill needs go in `.claude/settings.json`, merged with the existing ones.

## Updating a skill

Replace its folder with the upstream version, update the README row, update the
skills gallery, commit, push.

## Skills gallery

`gallery/` holds a searchable page of every skill installed in the session
(this repo, `~/.claude/skills`, Anthropic's synced skills and plugins), published
as the claude.ai artifact with slug `7fa7ccec-aa58-4405-90b3-945198495106`.
Whenever a skill is added, updated or removed, and whenever the owner asks to
refresh the gallery:

1. Add or fix the skill's line in `gallery/descricoes.json`. Every description
   shown in the gallery is in Brazilian Portuguese: write one or two plain
   sentences for each new skill (keys: `r:` this repo, `e:` environment,
   `a:` Anthropic, `p:` plugin skill, `plugin:` the plugin itself).
2. Run `python3 gallery/build.py`. It rewrites `gallery/skills.json` and lists
   any skill still missing a Portuguese description; fix those and run it again.
3. Republish the artifact with the claude-artifacts `publish_files` tool:
   slug above, `base_version` from `get_artifact`, files `gallery/index.html`
   as `index.html` and `gallery/skills.json` as `skills.json`. Pass
   `shared_live` if `get_artifact` reports the artifact as shared.
4. Commit the changed `gallery/` files with the skill.

Keep the page's look (Literata, white or night ground, carmine and prussian
blue); use the impeccable skill for any visual change.
