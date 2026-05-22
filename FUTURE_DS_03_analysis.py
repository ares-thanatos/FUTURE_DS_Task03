# =============================================================
# FUTURE INTERNS — DATA SCIENCE & ANALYTICS
# Task 3: Marketing Funnel & Conversion Performance Analysis
# Repository: FUTURE_DS_03
# =============================================================

import json

# ─────────────────────────────────────────────
# DATASET: Simulated B2C E-Commerce Marketing Funnel (FY 2024)
# ─────────────────────────────────────────────
channel_data = {
    "Organic Search": {"visitors": 18400, "leads": 3220, "prospects": 1450, "trials": 580,  "customers": 174, "spend": 2800},
    "Paid Search":    {"visitors": 12600, "leads": 2520, "prospects": 882,  "trials": 441,  "customers": 176, "spend": 18500},
    "Social Media":   {"visitors": 22100, "leads": 2210, "prospects": 663,  "trials": 265,  "customers": 53,  "spend": 9200},
    "Email":          {"visitors": 8400,  "leads": 2940, "prospects": 1470, "trials": 735,  "customers": 294, "spend": 1200},
    "Referral":       {"visitors": 5200,  "leads": 1196, "prospects": 598,  "trials": 359,  "customers": 180, "spend": 800},
    "Direct":         {"visitors": 9100,  "leads": 1365, "prospects": 546,  "trials": 218,  "customers": 98,  "spend": 0},
}

months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
monthly_visitors  = [38200,36800,41500,44200,48600,52100,49800,51300,55700,58200,62400,71000]
monthly_customers = [310,298,345,380,422,468,441,459,501,538,592,712]
monthly_spend     = [28000,27500,31200,33800,36500,39800,37200,38600,42100,44800,48200,55000]

# ─────────────────────────────────────────────
# STEP 1: FUNNEL TOTALS
# ─────────────────────────────────────────────
total_visitors  = sum(d["visitors"]  for d in channel_data.values())
total_leads     = sum(d["leads"]     for d in channel_data.values())
total_prospects = sum(d["prospects"] for d in channel_data.values())
total_trials    = sum(d["trials"]    for d in channel_data.values())
total_customers = sum(d["customers"] for d in channel_data.values())
total_spend     = sum(d["spend"]     for d in channel_data.values())

print("=" * 55)
print("  MARKETING FUNNEL ANALYSIS — FUTURE_DS_03")
print("=" * 55)
print(f"\n{'Stage':<15} {'Volume':>10} {'CVR from prev':>15} {'Drop-off':>10}")
print("-" * 55)
stages = [
    ("Visitors",  total_visitors),
    ("Leads",     total_leads),
    ("Prospects", total_prospects),
    ("Trials",    total_trials),
    ("Customers", total_customers),
]
for i, (name, val) in enumerate(stages):
    if i == 0:
        print(f"{name:<15} {val:>10,} {'—':>15} {'—':>10}")
    else:
        prev = stages[i-1][1]
        cvr  = val / prev * 100
        drop = 100 - cvr
        print(f"{name:<15} {val:>10,} {cvr:>14.1f}% {drop:>9.1f}%")

# ─────────────────────────────────────────────
# STEP 2: OVERALL KPIs
# ─────────────────────────────────────────────
overall_cvr = total_customers / total_visitors * 100
avg_cac     = total_spend / total_customers

print(f"\n{'─'*55}")
print(f"  Overall CVR  : {overall_cvr:.2f}%")
print(f"  Total Spend  : ${total_spend:,}")
print(f"  Avg. CAC     : ${avg_cac:.2f}")
print(f"{'─'*55}")

# ─────────────────────────────────────────────
# STEP 3: CHANNEL PERFORMANCE
# ─────────────────────────────────────────────
print(f"\n{'Channel':<18} {'CVR%':>6} {'CAC($)':>9} {'Customers':>10}")
print("-" * 48)
for name, d in channel_data.items():
    cvr = d["customers"] / d["visitors"] * 100
    cac = d["spend"] / d["customers"] if d["spend"] > 0 else 0
    cac_str = f"${cac:.2f}" if cac > 0 else "—"
    print(f"{name:<18} {cvr:>5.2f}% {cac_str:>9} {d['customers']:>10}")

# ─────────────────────────────────────────────
# STEP 4: KEY INSIGHTS
# ─────────────────────────────────────────────
print(f"\n{'=' * 55}")
print("  KEY INSIGHTS")
print("=" * 55)
print("""
1. CRITICAL DROP-OFF: 82.3% of visitors never become leads.
   Top-of-funnel optimisation is the highest-priority fix.

2. EMAIL IS THE STAR: CVR of 3.50% and CAC of only $4.08.
   Email outperforms every other channel by 2-8x.

3. SOCIAL MEDIA DRAIN: $9,200 spent for 53 customers.
   CAC = $173.58 — 5x the average. Needs immediate audit.

4. REFERRAL OPPORTUNITY: 3.46% CVR with $800 spend ($4.44 CAC).
   A structured referral program could 10x this channel.

5. TRIAL CONVERSION GAP: 62.5% of trial users don't purchase.
   Better onboarding + urgency tactics can close this.

6. Q4 SEASONALITY: December produces 2.3x more customers
   than January. Budget should skew toward Q4 campaigns.
""")

# ─────────────────────────────────────────────
# STEP 5: RECOMMENDATIONS
# ─────────────────────────────────────────────
print("=" * 55)
print("  ACTIONABLE RECOMMENDATIONS")
print("=" * 55)
recommendations = [
    ("1 [HIGH]", "Redesign landing pages & CTAs",
     "A/B test above-fold content, simplify lead forms, add\n"
     "         social proof. Even +5% V→L CVR = 3,790 more leads/yr."),
    ("2 [HIGH]", "Scale email marketing budget",
     "Email CAC is $4.08 vs $33.33 average. Double investment\n"
     "         to capture 500+ additional customers at 8x better ROI."),
    ("3 [HIGH]", "Launch a structured referral program",
     "Incentivise existing customers (give $10/get $10). Even\n"
     "         doubling referral volume adds ~180 customers for <$5k."),
    ("4 [MED]",  "Improve trial onboarding sequence",
     "Implement 7-day email nurture + milestone notifications.\n"
     "         10% improvement in T→C = ~260 more customers/year."),
    ("5 [MED]",  "Reallocate social media budget",
     "Move 40% of social spend ($3,680) to Email + Referral.\n"
     "         Projected gain: 70+ additional customers per quarter."),
]
for rec_id, title, detail in recommendations:
    print(f"\n  {rec_id}: {title}")
    print(f"         {detail}")

print(f"\n{'─'*55}")
print("  Analysis complete. See FUTURE_DS_03_Dashboard.html")
print("  for the interactive visualisation.")
print(f"{'─'*55}\n")
