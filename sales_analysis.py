"""
Retail sales analysis - first six months (NZD)
"""
import pandas as pd

df = pd.DataFrame({
    "Month": ["January", "February", "March", "April", "May", "June"],
    "Revenue": [80000, 85000, 82000, 95000, 110000, 130000],
    "Products": [400, 420, 410, 450, 500, 550],
})

# ---------------- Part A ----------------
total_revenue = df["Revenue"].sum()
avg_revenue = df["Revenue"].mean()
best = df.loc[df["Revenue"].idxmax()]
worst = df.loc[df["Revenue"].idxmin()]
total_products = df["Products"].sum()
df["Rev_per_product"] = df["Revenue"] / df["Products"]
pct_jan_jun = (df["Revenue"].iloc[-1] - df["Revenue"].iloc[0]) / df["Revenue"].iloc[0] * 100

print("PART A")
print(f"1. Total revenue: ${total_revenue:,.0f}")
print(f"2. Average monthly revenue: ${avg_revenue:,.2f}")
print(f"3. Highest revenue month: {best['Month']} (${best['Revenue']:,.0f})")
print(f"4. Lowest revenue month: {worst['Month']} (${worst['Revenue']:,.0f})")
print(f"5. Total products sold: {total_products:,}")
print("6. Average revenue per product:")
print(df[["Month", "Rev_per_product"]].round(2).to_string(index=False))
print(f"7. Revenue increase Jan -> Jun: {pct_jan_jun:.2f}%")

# ---------------- Part B ----------------
df["Rev_change"] = df["Revenue"].diff()
df["Rev_pct_change"] = df["Revenue"].pct_change() * 100

print("\nPART B")
consistent = (df["Rev_change"].dropna() > 0).all()
print(f"1. Revenue increased every month? {'Yes' if consistent else 'No'}")
declines = df.loc[df["Rev_change"] < 0, "Month"].tolist()
print(f"2. Month(s) with a decline vs previous month: {declines}")
feb, mar = df.loc[1, "Revenue"], df.loc[2, "Revenue"]
print(f"3. Feb -> Mar change: ${mar - feb:,.0f} ({(mar - feb) / feb * 100:.2f}%)")
print(f"4. Products sold increased Jan -> Jun? {df['Products'].iloc[-1] > df['Products'].iloc[0]} "
      f"({df['Products'].iloc[0]} -> {df['Products'].iloc[-1]}, "
      f"{(df['Products'].iloc[-1] / df['Products'].iloc[0] - 1) * 100:.1f}%)")
rpp0, rpp1 = df["Rev_per_product"].iloc[0], df["Rev_per_product"].iloc[-1]
print(f"5. Revenue per product increased Jan -> Jun? {rpp1 > rpp0} "
      f"(${rpp0:.2f} -> ${rpp1:.2f}, {(rpp1 / rpp0 - 1) * 100:.1f}%)")

# ---------------- Part C (written as comments) ----------------
# KEY FINDINGS
# 1. Revenue totalled $582,000 (avg $97,000/month) and grew 62.5% from January
#    ($80,000) to June ($130,000), the best month. March was the only decline
#    (-$3,000, -3.53% vs February).
# 2. Growth accelerated in Q2: monthly increases of +$13,000, +$15,000 and
#    +$20,000 in April-June, versus a flat, slightly volatile Q1.
# 3. Units sold rose 37.5% (400 -> 550) while revenue per product rose from
#    $200.00 to $236.36 (+18.2%). Total sold: 2,730 products.
#
# VOLUME vs PRICE/MIX
# Both. Volume (+37.5%) is the larger driver, but average revenue per product
# also rose (+18.2%), suggesting higher prices, a richer product mix or fewer
# discounts. 1.375 x 1.182 = 1.625, i.e. the 62.5% revenue growth.
# (Association only - the data cannot prove cause.)
#
# RECOMMENDATIONS
# 1. Protect and scale the volume momentum: plan inventory and staffing for
#    continued Q2-level demand, and repeat whatever marketing/promotions ran
#    in April-June.
# 2. Sustain the rise in revenue per product: keep promoting higher-value
#    items, bundles and upsells, and avoid heavy discounting; test price and
#    mix changes while monitoring unit sales. Also investigate the March dip
#    so it can be avoided.


# ---------------- CALCULATED RESULTS (output of this script) ----------------
# PART A
# 1. Total revenue: $582,000
# 2. Average monthly revenue: $97,000.00
# 3. Highest revenue month: June ($130,000)
# 4. Lowest revenue month: January ($80,000)
# 5. Total products sold: 2,730
# 6. Average revenue per product:
#    Month  Rev_per_product
#  January           200.00
# February           202.38
#    March           200.00
#    April           211.11
#      May           220.00
#     June           236.36
# 7. Revenue increase Jan -> Jun: 62.50%
# 
# PART B
# 1. Revenue increased every month? No
# 2. Month(s) with a decline vs previous month: ['March']
# 3. Feb -> Mar change: $-3,000 (-3.53%)
# 4. Products sold increased Jan -> Jun? True (400 -> 550, 37.5%)
# 5. Revenue per product increased Jan -> Jun? True ($200.00 -> $236.36, 18.2%)
