import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
