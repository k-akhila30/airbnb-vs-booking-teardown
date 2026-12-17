"""Reproduce derived metrics + charts for Airbnb vs Booking teardown (Q3 2026).
Reads data/kpi_comparison.csv (every input sourced), writes charts/*.svg and prints derived table.
Run: python3 analysis.py
"""
import csv, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(ROOT / "data/kpi_comparison.csv")))
def get(company, metric):
    for r in rows:
        if r["company"] == company and r["metric"] == metric:
            return float(r["value"])
    raise KeyError((company, metric))

# --- Derived metrics ---
ab_rev, ab_gbv, ab_n = get("Airbnb","revenue_usd_m"), get("Airbnb","gross_booking_value_usd_m"), get("Airbnb","nights_and_seats_booked_m")
bk_adj, bk_gaap, bk_gb, bk_n = get("Booking Holdings","revenue_adjusted_usd_m"), get("Booking Holdings","revenue_gaap_usd_m"), get("Booking Holdings","gross_bookings_usd_m"), get("Booking Holdings","room_nights_m")
derived = {
 "Airbnb implied take rate %": ab_rev/ab_gbv*100,
 "Booking adjusted take rate %": bk_adj/bk_gb*100,
 "Booking GAAP take rate % (incl FTC)": bk_gaap/bk_gb*100,
 "Airbnb GBV per night $": ab_gbv/ab_n,
 "Booking gross bookings per room night $*": bk_gb/bk_n,
 "Airbnb revenue per night $": ab_rev/ab_n,
 "Booking adj revenue per room night $*": bk_adj/bk_n,
 "Airbnb adj EBITDA per night $": get("Airbnb","adjusted_ebitda_usd_m")/ab_n,
 "Booking adj EBITDA per room night $*": get("Booking Holdings","adjusted_ebitda_usd_m")/bk_n,
 "Booking merchant share of gross bookings %": get("Booking Holdings","merchant_gross_bookings_usd_m")/bk_gb*100,
 "Scale ratio Booking/Airbnb nights": bk_n/ab_n,
 "Scale ratio Booking/Airbnb gross bookings": bk_gb/ab_gbv,
 "Nights growth delta (pts, ABNB-BKNG)": 16.0-6.7,
 "Gross bookings growth delta (pts)": 21.1-9.6,
 "Revenue growth delta (pts, ABNB vs BKNG adj)": 18.9-8.7,
}
print("* Booking per-room-night figures include flights/cars/attractions in numerator; directional only.\n")
for k,v in derived.items(): print(f"{k:55s} {v:8.2f}")

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False})
AB, BK = "#FF5A5F", "#003580"

# Chart 1: growth head-to-head
labels=["Nights","Gross bookings\n/ GBV","Revenue\n(BKNG adj.)","Adj. EBITDA"]
ab=[16.0,21.1,18.9,22.3]; bk=[6.7,9.6,8.7,9.0]
fig,ax=plt.subplots(figsize=(7,3.6)); x=range(len(labels))
ax.bar([i-.2 for i in x],ab,.4,color=AB,label="Airbnb"); ax.bar([i+.2 for i in x],bk,.4,color=BK,label="Booking Holdings")
for i,(a,b) in enumerate(zip(ab,bk)):
    ax.text(i-.2,a+.5,f"{a:.1f}%",ha="center",fontsize=9); ax.text(i+.2,b+.5,f"{b:.1f}%",ha="center",fontsize=9)
ax.set_xticks(list(x)); ax.set_xticklabels(labels); ax.set_ylabel("YoY growth, Q3 2026 (%)")
ax.set_title("Airbnb is growing ~2x faster on every top-line metric"); ax.legend(frameon=False); fig.tight_layout()
fig.savefig(ROOT/"charts/growth_head_to_head.svg",dpi=200); plt.close(fig)

# Chart 2: scale vs monetization
fig,axes=plt.subplots(1,2,figsize=(7,3.6))
axes[0].bar(["Airbnb","Booking"],[ab_n,bk_n],color=[AB,BK]); axes[0].set_ylabel("Nights (M)")
axes[0].set_title("Scale: Booking 2.2x nights")
for i,v in enumerate([ab_n,bk_n]): axes[0].text(i,v+8,f"{v:.0f}M",ha="center")
axes[1].bar(["Airbnb","Booking\n(adj.)","Booking\n(GAAP)"],[derived["Airbnb implied take rate %"],derived["Booking adjusted take rate %"],derived["Booking GAAP take rate % (incl FTC)"]],color=[AB,BK,"#7aa7d9"])
axes[1].set_ylabel("Revenue / gross bookings (%)"); axes[1].set_title("Monetization: near-identical take rates")
for i,v in enumerate([derived["Airbnb implied take rate %"],derived["Booking adjusted take rate %"],derived["Booking GAAP take rate % (incl FTC)"]]): axes[1].text(i,v+.4,f"{v:.1f}%",ha="center")
fig.tight_layout(); fig.savefig(ROOT/"charts/scale_vs_monetization.svg",dpi=200); plt.close(fig)

# Chart 3: per-night economics
labels2=["Gross bookings\nper night*","Revenue\nper night*","Adj. EBITDA\nper night*"]
ab2=[derived["Airbnb GBV per night $"],derived["Airbnb revenue per night $"],derived["Airbnb adj EBITDA per night $"]]
bk2=[derived["Booking gross bookings per room night $*"],derived["Booking adj revenue per room night $*"],derived["Booking adj EBITDA per room night $*"]]
fig,ax=plt.subplots(figsize=(7,3.6)); x=range(len(labels2))
ax.bar([i-.2 for i in x],ab2,.4,color=AB,label="Airbnb"); ax.bar([i+.2 for i in x],bk2,.4,color=BK,label="Booking (adj.)")
for i,(a,b) in enumerate(zip(ab2,bk2)):
    ax.text(i-.2,a+4,f"${a:.0f}",ha="center",fontsize=9); ax.text(i+.2,b+4,f"${b:.0f}",ha="center",fontsize=9)
ax.set_xticks(list(x)); ax.set_xticklabels(labels2); ax.set_ylabel("USD per night, Q3 2026")
ax.set_title("Airbnb earns more per night; Booking wins on volume")
ax.legend(frameon=False); fig.tight_layout(); fig.savefig(ROOT/"charts/per_night_economics.svg",dpi=200); plt.close(fig)
print("\nCharts written to charts/")
