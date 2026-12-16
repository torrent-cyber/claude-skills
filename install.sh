#!/bin/sh
# Copies every skill and agent in this repository into ~/.claude, so they work
# in every project on this machine. Run it again after a `git pull` to update.
# Pass --hooks to also wire Impeccable's design-check hooks at user level.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
dest=${CLAUDE_CONFIG_DIR:-$HOME/.claude}
mkdir -p "$dest/skills" "$dest/agents"
for d in "$here"/.claude/skills/*/; do
  name=$(basename "$d")
  rm -rf "$dest/skills/$name"
  cp -R "$d" "$dest/skills/$name"
  echo "skill: $name"
done
for f in "$here"/.claude/agents/*.md; do
  [ -e "$f" ] || continue
  cp "$f" "$dest/agents/"
  echo "agent: $(basename "$f" .md)"
done
if [ "${1:-}" = "--hooks" ] && [ -x "$dest/skills/impeccable/scripts/impeccable" ]; then
  (cd "$HOME" && "$dest/skills/impeccable/scripts/impeccable" hooks on)
fi
echo "Installed into $dest. Restart Claude Code to load them."
