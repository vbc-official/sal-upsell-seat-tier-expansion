#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="368"
SKILL_SLUG="sal-upsell-seat-tier-expansion"
REPO_URL="https://github.com/vbc-official/sal-upsell-seat-tier-expansion.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Usage & Entitlement Telemetry" "Seat utilization %, API/storage consumption vs. cap, and gated-feature click logs."
  printf '  - %s: %s\n' "Account Org Chart & Whitespace" "Current deployed departments vs. unpenetrated business units or subsidiaries."
  printf '  - %s: %s\n' "Health & Support Gate" "Current Health Score (>= 75) and zero open critical support escalations."
  printf '  - %s: %s\n' "Expansion Pricing & Packaging" "Tier upgrade paths, volume discount bands, and co-terming rules."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Automated telemetry alert rules for seat/usage caps and gated-feature interest."
  printf '%s\n' "2. [ ] Account whitespace map showing penetrated vs. target departments."
  printf '%s\n' "3. [ ] Co-termed expansion proposal template and CSM-to-AE handoff rulebook."
  printf '%s\n' "4. [ ] NRR and expansion pipeline dashboard segmented by upsell vs. cross-sell."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
