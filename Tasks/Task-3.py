# DSA0505 - Task 3: Data Wrangling
# Name: Gourav Sharma | Reg No: 192424388
import pandas as pd

# Task: data collection (sample restaurant data, two sources)
web = pd.DataFrame({"id": [1, 2, 3, 3], "name": ["Spice Hub", "Dosa Point", "Pizza Den", "Pizza Den"],
                    "area": ["Adyar", "T Nagar", "Velachery", "Velachery"],
                    "rating": ["4.2", "3.8", "7.5", "7.5"], "cost": [450, None, 600, 600]})
app = pd.DataFrame({"id": [4, 5], "name": ["Biryani Box", "Cafe Leaf"],
                    "area": ["Adyar", "T Nagar"], "rating": ["4.6", None], "cost": [500, 300]})

# Step 1: Discover
raw = pd.concat([web, app], ignore_index=True)
print("1. DISCOVER\nShape:", raw.shape, "\nMissing:", raw.isna().sum().sum(),
      "\nDuplicates:", raw.duplicated().sum())

# Step 2: Structure (fix types and column names)
df = raw.rename(columns={"id": "rest_id"})
df["rating"] = pd.to_numeric(df["rating"])

# Step 3: Clean (duplicates, invalid and missing values)
df = df.drop_duplicates().copy()
df.loc[~df["rating"].between(0, 5), "rating"] = float("nan")
for col in ["rating", "cost"]:
    df[col] = df[col].fillna(df[col].median())

# Step 4: Enrich (merge a city zone table)
zones = pd.DataFrame({"area": ["Adyar", "T Nagar", "Velachery"],
                      "city_zone": ["South", "Central", "South"]})
df = df.merge(zones, on="area", how="left")

# Step 5: Validate
assert df["rating"].between(0, 5).all()
assert df["rest_id"].is_unique
assert df.notna().all().all()
print("\n5. VALIDATE: all checks passed")

# Filtering, sorting and aggregating
top = df[df["rating"] >= 4].sort_values("rating", ascending=False)
summary = df.groupby("city_zone", as_index=False).agg(
    restaurants=("rest_id", "count"), avg_rating=("rating", "mean"), avg_cost=("cost", "mean")).round(2)

# Step 6: Publish
df.to_csv("clean_restaurants.csv", index=False)
print("\n6. PUBLISH (clean data)\n", df.to_string(index=False))
print("\nTop rated\n", top[["name", "rating"]].to_string(index=False))
print("\nZone summary\n", summary.to_string(index=False))

# Visualisation (black and white)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "serif", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})

# Figure 1: wrangling process
fig, ax = plt.subplots(figsize=(6.5, 0.8))
ax.axis("off"); ax.set_xlim(-0.5, 5.5); ax.set_ylim(-0.5, 0.5)
for i, step in enumerate(["Discover", "Structure", "Clean", "Enrich", "Validate", "Publish"]):
    ax.text(i, 0, step, ha="center", va="center", bbox=dict(boxstyle="square,pad=0.5", fc="white", ec="black"))
    if i < 5:
        ax.annotate("", (i + 0.66, 0), (i + 0.44, 0), arrowprops=dict(arrowstyle="->"))
fig.savefig("fig1.png", dpi=200, bbox_inches="tight"); plt.close(fig)

def bars(ax, x, y, title):
    b = ax.bar(x, y, color="#555555", width=0.6)
    ax.bar_label(b, fmt="%g"); ax.set_title(title, fontsize=10); ax.margins(y=0.15)

# Figure 2: data quality before and after
fig, ax = plt.subplots(1, 3, figsize=(6.5, 2.2))
invalid = lambda d: int((pd.to_numeric(d["rating"]) > 5).sum())
for a, title, vals in zip(ax, ["Missing values", "Duplicate rows", "Invalid ratings"],
        [(raw.isna().sum().sum(), df.isna().sum().sum()),
         (raw.duplicated().sum(), df.duplicated().sum()), (invalid(raw), invalid(df))]):
    bars(a, ["Before", "After"], [int(v) for v in vals], title)
fig.tight_layout(); fig.savefig("fig2.png", dpi=200); plt.close(fig)

# Figure 3: ratings and zone cost
fig, ax = plt.subplots(1, 2, figsize=(6.5, 2.6), gridspec_kw={"width_ratios": [2, 1]})
bars(ax[0], df["name"], df["rating"], "Rating by restaurant")
ax[0].tick_params(axis="x", rotation=25)
bars(ax[1], summary["city_zone"], summary["avg_cost"], "Average cost by zone (Rs)")
fig.tight_layout(); fig.savefig("fig3.png", dpi=200); plt.close(fig)