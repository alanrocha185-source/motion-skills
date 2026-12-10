#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-all}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$REPO_ROOT/skills"

LEGACY_NAMES=(
  "clean-3d-ui-motion"
  "commercial-brand-motion"
  "documentary-collage-motion"
  "earnedits-viral-motion"
)

install_to() {
  local dest_base="$1"
  mkdir -p "$dest_base"
  for old_name in "${LEGACY_NAMES[@]}"; do
    if [ -d "$dest_base/$old_name" ]; then
      rm -rf "$dest_base/$old_name"
      echo "[CLEAN] Removido nome antigo: $dest_base/$old_name"
    fi
  done
  for skill_dir in "$SKILLS_SRC"/*/; do
    local skill_name
    skill_name="$(basename "$skill_dir")"
    rm -rf "$dest_base/$skill_name"
    cp -R "$skill_dir" "$dest_base/$skill_name"
    echo "[OK] $skill_name -> $dest_base/$skill_name"
  done
}

case "$TARGET" in
  antigravity) install_to "$HOME/.gemini/config/skills" ;;
  claude)      install_to "$HOME/.claude/skills" ;;
  cursor)      install_to "$HOME/.cursor/skills" ;;
  codex)       install_to "$HOME/.codex/skills" ;;
  windsurf)    install_to "$HOME/.codeium/windsurf/skills" ;;
  all)
    install_to "$HOME/.gemini/config/skills"
    install_to "$HOME/.claude/skills"
    install_to "$HOME/.cursor/skills"
    install_to "$HOME/.codex/skills"
    install_to "$HOME/.codeium/windsurf/skills"
    ;;
  *)
    echo "Uso: ./install.sh [all|antigravity|claude|cursor|codex|windsurf]"
    exit 1
    ;;
esac

echo "Concluido! Reinicie ou abra uma nova sessao na sua IA para carregar as skills."
