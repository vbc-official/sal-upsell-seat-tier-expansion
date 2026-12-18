---
name: sal-upsell-seat-tier-expansion
description: >-
  Use when: Building repeatable expansion playbooks when customers hit seat caps, usage limits, or adjacent workflow needs. Systematizes expansion and cross-sell motions triggered by usage thresholds, feature gates, and organizational growth to drive high-margin Net Revenue Retention. Produces: Automated telemetry alert rules for seat/usage caps and gated-feature interest. | Kích hoạt khi cần: Nhận diện cơ hội Upsell và Cross-sell kích hoạt theo mức độ sử dụng - Hệ thống hóa hoạt động mở rộng gói và bán chéo dựa trên ngưỡng sử dụng thực tế, giới hạn tính năng và quy mô tổ chức để thúc đẩy tăng trưởng Net Revenue Retention biên lợi nhuận cao..
---

# Identifying Usage-Triggered Expansion and Cross-Sell Opportunities (Nhận diện cơ hội Upsell và Cross-sell kích hoạt theo mức độ sử dụng)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Sales, CRM & Customer Success | **Repository:** `vbc-official/sal-upsell-seat-tier-expansion`
> **VI Summary:** Hệ thống hóa hoạt động mở rộng gói và bán chéo dựa trên ngưỡng sử dụng thực tế, giới hạn tính năng và quy mô tổ chức để thúc đẩy tăng trưởng Net Revenue Retention biên lợi nhuận cao.

## 1. When to Use / Khi nào kích hoạt
- Building repeatable expansion playbooks when customers hit seat caps, usage limits, or adjacent workflow needs.
- Defining clear handoff and co-selling rules between Customer Success Managers and Account Executives/AMs.
- Increasing Net Revenue Retention (NRR) without relying solely on annual price uplifts.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Earn the right to expand: never pitch an upsell to an account with unresolved P1 tickets or sub-60% adoption.
- Anchor expansion pitches on verified usage signals and incremental ROI, not internal quota pressure.
- Use product-qualified expansion signals (PQLs) to time outreach when the customer naturally feels capacity friction.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Usage & Entitlement Telemetry** | Seat utilization %, API/storage consumption vs. cap, and gated-feature click logs. |
| **Account Org Chart & Whitespace** | Current deployed departments vs. unpenetrated business units or subsidiaries. |
| **Health & Support Gate** | Current Health Score (>= 75) and zero open critical support escalations. |
| **Expansion Pricing & Packaging** | Tier upgrade paths, volume discount bands, and co-terming rules. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Configure Automated Expansion Signal Alerts
  - Set telemetry triggers when seat utilization exceeds 85%, usage hits 80% of quota, or users attempt gated tier features.
  - Track organizational triggers such as M&A, new department head hires, or regional office openings.

### Step 2: Verify Account Readiness Before Pitching
  - Confirm the account is Green (Health >= 75), has realized initial value, and has no open critical support issues.
  - Review current contract terms to determine whether the expansion should co-term with the main renewal.

### Step 3: Run Consultative Expansion Discovery
  - Share observed usage trends with the Champion ('Your team hit 92% seat capacity and 3 new managers requested access').
  - Explore the business outcome of the new team or higher tier rather than simply quoting extra licenses.

### Step 4: Coordinate CSM and AE/AM Roles
  - Have the CSM introduce the business case and warm stakeholder context; let the AE/AM lead commercial negotiation if separate.
  - Provide a simple, co-termed Order Form or self-serve upgrade path to minimize procurement friction.

### Step 5: Track Expansion Pipeline and Post-Upgrade Adoption
  - Monitor expansion win rate, average expansion ACV, and contribution to Net Revenue Retention (NRR).
  - Trigger a mini-onboarding check-in for newly added departments or upgraded modules.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Expansion Eligibility Gate: Health Score >= 75 AND Zero open P1/P2 escalations > 7 days old.
- Net Revenue Retention (NRR) = (Starting ARR + Expansion - Contraction - Churn) / Starting ARR.
- Co-Term Formula: Prorated Expansion Value = (Annual Upgrade Price / 365) * Remaining Days in Current Term.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Pitching add-on modules to an account that has not yet adopted the core product.
- [!] Creating channel conflict between CSMs and AEs due to unclear expansion commission or ownership rules.
- [!] Surprise true-up invoices at year-end instead of proactive mid-year capacity conversations.

### Verification Checklist
- [ ] Automated telemetry alert rules for seat/usage caps and gated-feature interest.
- [ ] Account whitespace map showing penetrated vs. target departments.
- [ ] Co-termed expansion proposal template and CSM-to-AE handoff rulebook.
- [ ] NRR and expansion pipeline dashboard segmented by upsell vs. cross-sell.
