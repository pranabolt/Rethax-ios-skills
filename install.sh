#!/bin/bash
# Install the ios-* skills for every AI coding agent on this Mac, for all your projects.
# Made by Rethax (@rethaxman on X).
#
#   ./install.sh            link the skills into each agent's global skills folder
#   ./install.sh --copy     copy them instead (for an agent that does not follow symlinks)
#   ./install.sh --remove   remove them from every folder
#
# Folders (checked 2026-12-02; all use the same SKILL.md format):
#   ~/.claude/skills   Claude Code (also read by OpenCode and GitHub Copilot)
#   ~/.agents/skills   shared folder: Codex, Gemini CLI, OpenCode, GitHub Copilot, Cursor
#   ~/.grok/skills     Grok Build (only if ~/.grok exists)
#   ~/.cursor/skills   Cursor (only if ~/.cursor exists)
# Add another folder with:  EXTRA_SKILLS_DIRS="$HOME/.foo/skills:$HOME/.bar/skills" ./install.sh
set -euo pipefail

SRC="$(cd "$(dirname "$0")" && pwd)/skills"
MODE="${1:-link}"

TARGETS=("$HOME/.claude/skills" "$HOME/.agents/skills")
[ -d "$HOME/.grok" ] && TARGETS+=("$HOME/.grok/skills")
[ -d "$HOME/.cursor" ] && TARGETS+=("$HOME/.cursor/skills")
if [ -n "${EXTRA_SKILLS_DIRS:-}" ]; then
  IFS=':' read -r -a EXTRA <<< "$EXTRA_SKILLS_DIRS"
  TARGETS+=("${EXTRA[@]}")
fi

chmod +x "$SRC"/*/scripts/*.py 2>/dev/null || true

for DEST in "${TARGETS[@]}"; do
  [ "$MODE" = "--remove" ] || mkdir -p "$DEST"
  [ -d "$DEST" ] || continue
  count=0
  for dir in "$SRC"/ios-*; do
    name="$(basename "$dir")"
    target="$DEST/$name"
    if [ -e "$target" ] || [ -L "$target" ]; then rm -rf "$target"; fi
    case "$MODE" in
      --remove) ;;
      --copy) cp -R "$dir" "$target" ;;
      *) ln -s "$dir" "$target" ;;
    esac
    count=$((count + 1))
  done
  case "$MODE" in
    --remove) echo "removed $count skills from $DEST" ;;
    --copy)   echo "copied  $count skills to   $DEST" ;;
    *)        echo "linked  $count skills into $DEST" ;;
  esac
done

[ "$MODE" = "--remove" ] && exit 0
cat <<'EOF'

Done. iOS app skills by Rethax (@rethaxman on X).
Restart your agent, open your app's folder, and type:
  Claude Code, Grok Build:  /ios-next
  Codex:                    $ios-next   (or /skills)
  Gemini CLI, OpenCode, Copilot, Cursor and others:  "use the ios-next skill"
It runs the next step, then asks before continuing.
See AGENTS.md section in README for agents without skills support.
EOF
