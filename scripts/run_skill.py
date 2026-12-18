#!/usr/bin/env python3
"""Python runner and input validator for sal-upsell-seat-tier-expansion."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "368",
  "slug": "sal-upsell-seat-tier-expansion",
  "title": "Identifying Usage-Triggered Expansion and Cross-Sell Opportunities",
  "description": "Systematizes expansion and cross-sell motions triggered by usage thresholds, feature gates, and organizational growth to drive high-margin Net Revenue Retention.",
  "category": "Sales, CRM & Customer Success",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Usage & Entitlement Telemetry",
      "detail": "Seat utilization %, API/storage consumption vs. cap, and gated-feature click logs."
    },
    {
      "field": "Account Org Chart & Whitespace",
      "detail": "Current deployed departments vs. unpenetrated business units or subsidiaries."
    },
    {
      "field": "Health & Support Gate",
      "detail": "Current Health Score (>= 75) and zero open critical support escalations."
    },
    {
      "field": "Expansion Pricing & Packaging",
      "detail": "Tier upgrade paths, volume discount bands, and co-terming rules."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Configure Automated Expansion Signal Alerts",
      "actions": [
        "Set telemetry triggers when seat utilization exceeds 85%, usage hits 80% of quota, or users attempt gated tier features.",
        "Track organizational triggers such as M&A, new department head hires, or regional office openings."
      ]
    },
    {
      "stepTitle": "Verify Account Readiness Before Pitching",
      "actions": [
        "Confirm the account is Green (Health >= 75), has realized initial value, and has no open critical support issues.",
        "Review current contract terms to determine whether the expansion should co-term with the main renewal."
      ]
    },
    {
      "stepTitle": "Run Consultative Expansion Discovery",
      "actions": [
        "Share observed usage trends with the Champion ('Your team hit 92% seat capacity and 3 new managers requested access').",
        "Explore the business outcome of the new team or higher tier rather than simply quoting extra licenses."
      ]
    },
    {
      "stepTitle": "Coordinate CSM and AE/AM Roles",
      "actions": [
        "Have the CSM introduce the business case and warm stakeholder context; let the AE/AM lead commercial negotiation if separate.",
        "Provide a simple, co-termed Order Form or self-serve upgrade path to minimize procurement friction."
      ]
    },
    {
      "stepTitle": "Track Expansion Pipeline and Post-Upgrade Adoption",
      "actions": [
        "Monitor expansion win rate, average expansion ACV, and contribution to Net Revenue Retention (NRR).",
        "Trigger a mini-onboarding check-in for newly added departments or upgraded modules."
      ]
    }
  ],
  "rules": [
    "Expansion Eligibility Gate: Health Score >= 75 AND Zero open P1/P2 escalations > 7 days old.",
    "Net Revenue Retention (NRR) = (Starting ARR + Expansion - Contraction - Churn) / Starting ARR.",
    "Co-Term Formula: Prorated Expansion Value = (Annual Upgrade Price / 365) * Remaining Days in Current Term."
  ],
  "pitfalls": [
    "Pitching add-on modules to an account that has not yet adopted the core product.",
    "Creating channel conflict between CSMs and AEs due to unclear expansion commission or ownership rules.",
    "Surprise true-up invoices at year-end instead of proactive mid-year capacity conversations."
  ],
  "checklist": [
    "Automated telemetry alert rules for seat/usage caps and gated-feature interest.",
    "Account whitespace map showing penetrated vs. target departments.",
    "Co-termed expansion proposal template and CSM-to-AE handoff rulebook.",
    "NRR and expansion pipeline dashboard segmented by upsell vs. cross-sell."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
