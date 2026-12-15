#!/usr/bin/env bash
set -euo pipefail

# Cross-platform macOS & Linux restoration script for antigravity-skills-vault

DRY_RUN=0
UPDATE_EXISTING=0
SKIP_PLUGINS=0
COLLECTION="All"
TARGET_SKILLS_DIR="${HOME}/.gemini/config/skills"
TARGET_PLUGINS_DIR="${HOME}/.gemini/config/plugins"
AGENTS_SKILLS_DIR="${HOME}/.agents/skills"

usage() {
  cat <<EOF
Usage: $(basename "$0") [OPTIONS]
  --dry-run                Simulate restoration without copying or modifying files
  --update-existing        Back up conflicting installed skills before replacing
  --collection <name>      All | Psychology | ContentCreation | Coding | Other (default: All)
  --skip-plugins           Skip restoring local non-marketplace plugins
  --target-skills <dir>    Override destination skills directory
  --target-plugins <dir>   Override destination plugins directory
  -h, --help               Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=1; shift ;;
    --update-existing) UPDATE_EXISTING=1; shift ;;
    --skip-plugins) SKIP_PLUGINS=1; shift ;;
    --collection) COLLECTION="${2:-All}"; shift 2 ;;
    --target-skills) TARGET_SKILLS_DIR="$2"; shift 2 ;;
    --target-plugins) TARGET_PLUGINS_DIR="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VAULT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
TIMESTAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP_SKILLS_ROOT="${HOME}/.gemini/config/skills-backups/${TIMESTAMP}"
BACKUP_PLUGINS_ROOT="${HOME}/.gemini/config/plugins-backups/${TIMESTAMP}"

installed_cnt=0
updated_cnt=0
skipped_same_cnt=0
skipped_conflict_cnt=0
failed_cnt=0

sha256_file() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | awk '{print $1}'
  else
    python3 -c "import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],'rb').read()).hexdigest())" "$1"
  fi
}

count_files() {
  find "$1" -type f | wc -l | tr -d ' '
}

trees_equal() {
  local src="$1" dst="$2"
  [[ -f "${src}/SKILL.md" && -f "${dst}/SKILL.md" ]] || return 1
  [[ "$(sha256_file "${src}/SKILL.md")" == "$(sha256_file "${dst}/SKILL.md")" ]] || return 1
  [[ "$(count_files "$src")" == "$(count_files "$dst")" ]]
}

restore_one_skill() {
  local name="$1" src_dir="$2"
  local dst_dir="${TARGET_SKILLS_DIR}/${name}"
  local alt_dir="${AGENTS_SKILLS_DIR}/${name}"

  if [[ -d "$alt_dir" && ! -d "$dst_dir" ]]; then
    echo "[CONFLICT] '${name}' already exists in ${alt_dir}; skipping duplicate install." >&2
    ((skipped_conflict_cnt++)) || true
    return
  fi

  if [[ -d "$dst_dir" ]]; then
    if trees_equal "$src_dir" "$dst_dir"; then
      ((skipped_same_cnt++)) || true
      return
    fi
    if [[ "$UPDATE_EXISTING" -eq 0 ]]; then
      echo "[CONFLICT] '${name}' differs from installed copy (re-run with --update-existing to backup & replace)." >&2
      ((skipped_conflict_cnt++)) || true
      return
    fi
    if [[ "$DRY_RUN" -eq 1 ]]; then
      echo "[DRY-RUN] Backup '${dst_dir}' -> '${BACKUP_SKILLS_ROOT}/${name}' and update '${name}'"
      ((updated_cnt++)) || true
      return
    fi
    mkdir -p "$BACKUP_SKILLS_ROOT"
    cp -a "$dst_dir" "${BACKUP_SKILLS_ROOT}/${name}"
    rm -rf "$dst_dir"
    cp -a "$src_dir" "$dst_dir"
    if trees_equal "$src_dir" "$dst_dir"; then
      ((updated_cnt++)) || true
    else
      echo "[FAIL] Integrity check failed for '${name}' after update." >&2
      ((failed_cnt++)) || true
    fi
    return
  fi

  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY-RUN] Install '${name}' -> '${dst_dir}'"
    ((installed_cnt++)) || true
    return
  fi

  mkdir -p "$TARGET_SKILLS_DIR"
  if cp -a "$src_dir" "$dst_dir" && trees_equal "$src_dir" "$dst_dir"; then
    ((installed_cnt++)) || true
  else
    echo "[FAIL] Copy or integrity check failed for '${name}'." >&2
    ((failed_cnt++)) || true
  fi
}

echo "=== Antigravity Skills Vault Restore ($(uname -s)) ==="
echo "Vault Root     : ${VAULT_ROOT}"
echo "Target Skills  : ${TARGET_SKILLS_DIR}"
echo "Target Plugins : ${TARGET_PLUGINS_DIR}"
echo "Collection     : ${COLLECTION}"
echo "DryRun         : ${DRY_RUN}"
echo ""

if [[ "$COLLECTION" == "All" || "$COLLECTION" == "Psychology" ]]; then
  [[ -f "${VAULT_ROOT}/skills/human-psychology/SKILL.md" ]] && restore_one_skill "human-psychology" "${VAULT_ROOT}/skills/human-psychology"
fi

if [[ "$COLLECTION" == "All" || "$COLLECTION" == "ContentCreation" ]]; then
  [[ -f "${VAULT_ROOT}/skills/content-creation/SKILL.md" ]] && restore_one_skill "content-creation" "${VAULT_ROOT}/skills/content-creation"
  if [[ -d "${VAULT_ROOT}/skills/content-creation/individual-skills" ]]; then
    for d in "${VAULT_ROOT}/skills/content-creation/individual-skills"/*/; do
      [[ -d "$d" ]] && restore_one_skill "$(basename "$d")" "${d%/}"
    done
  fi
fi

if [[ "$COLLECTION" == "All" || "$COLLECTION" == "Coding" ]]; then
  [[ -f "${VAULT_ROOT}/skills/coding/SKILL.md" ]] && restore_one_skill "coding" "${VAULT_ROOT}/skills/coding"
  if [[ -d "${VAULT_ROOT}/skills/coding/individual-skills" ]]; then
    for d in "${VAULT_ROOT}/skills/coding/individual-skills"/*/; do
      [[ -d "$d" ]] && restore_one_skill "$(basename "$d")" "${d%/}"
    done
  fi
fi

if [[ "$COLLECTION" == "All" || "$COLLECTION" == "Other" ]]; then
  if [[ -d "${VAULT_ROOT}/skills/other/individual-skills" ]]; then
    for d in "${VAULT_ROOT}/skills/other/individual-skills"/*/; do
      [[ -d "$d" ]] && restore_one_skill "$(basename "$d")" "${d%/}"
    done
  fi
fi

if [[ "$SKIP_PLUGINS" -eq 0 && -d "${VAULT_ROOT}/plugins" ]]; then
  for p in "${VAULT_ROOT}/plugins"/*/; do
    [[ -d "$p" ]] || continue
    pname="$(basename "$p")"
    psrc="${p%/}"
    pdst="${TARGET_PLUGINS_DIR}/${pname}"
    if [[ -d "$pdst" ]]; then
      if [[ "$(count_files "$psrc")" == "$(count_files "$pdst")" ]]; then
        ((skipped_same_cnt++)) || true
      elif [[ "$UPDATE_EXISTING" -eq 0 ]]; then
        ((skipped_conflict_cnt++)) || true
      elif [[ "$DRY_RUN" -eq 1 ]]; then
        echo "[DRY-RUN] Backup & update plugin '${pname}'"
        ((updated_cnt++)) || true
      else
        mkdir -p "$BACKUP_PLUGINS_ROOT"
        cp -a "$pdst" "${BACKUP_PLUGINS_ROOT}/${pname}"
        rm -rf "$pdst"
        cp -a "$psrc" "$pdst"
        ((updated_cnt++)) || true
      fi
    elif [[ "$DRY_RUN" -eq 1 ]]; then
      echo "[DRY-RUN] Install plugin '${pname}' -> '${pdst}'"
      ((installed_cnt++)) || true
    else
      mkdir -p "$TARGET_PLUGINS_DIR"
      cp -a "$psrc" "$pdst"
      ((installed_cnt++)) || true
    fi
  done
fi

echo ""
echo "=== Restoration Summary ==="
echo "Installed (new)           : ${installed_cnt}"
echo "Updated (with backup)     : ${updated_cnt}"
echo "Skipped (already synced)  : ${skipped_same_cnt}"
echo "Skipped (version conflict): ${skipped_conflict_cnt}"
echo "Failed                    : ${failed_cnt}"

echo ""
echo "Review manifests/dependencies.json for system tools (git, python, node, ffmpeg, blender) and Marketplace plugin sign-in."
[[ "$failed_cnt" -eq 0 ]]
