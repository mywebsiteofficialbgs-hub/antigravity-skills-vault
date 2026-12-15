#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/mywebsiteofficialbgs-hub/antigravity-skills-vault.git}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PARENT_ROOT="$(cd "${SCRIPT_DIR}/.." 2>/dev/null && pwd || true)"
DRY_RUN=0

for arg in "$@"; do
  [[ "$arg" == "--dry-run" ]] && DRY_RUN=1
done

if ! command -v git >/dev/null 2>&1; then
  echo "Error: git is not installed. Please install git, sign into GitHub, and re-run." >&2
  exit 1
fi

if [[ -d "${PARENT_ROOT}/.git" && -f "${PARENT_ROOT}/manifests/skills-manifest.json" ]]; then
  CHECKOUT_DIR="$PARENT_ROOT"
else
  CHECKOUT_DIR="${HOME}/antigravity-skills-vault"
fi

echo "=== Antigravity Skills Vault Bootstrap ($(uname -s)) ==="
echo "Repository  : ${REPO_URL}"
echo "CheckoutDir : ${CHECKOUT_DIR}"

if [[ -d "${CHECKOUT_DIR}/.git" ]]; then
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY-RUN] Would run: git -C '${CHECKOUT_DIR}' pull --ff-only"
  else
    git -C "$CHECKOUT_DIR" pull --ff-only
  fi
else
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY-RUN] Would verify auth and clone: git clone '${REPO_URL}' '${CHECKOUT_DIR}'"
    git ls-remote "$REPO_URL" HEAD >/dev/null
  else
    git clone "$REPO_URL" "$CHECKOUT_DIR"
  fi
fi

exec "${CHECKOUT_DIR}/installers/restore-macos-linux.sh" "$@"
