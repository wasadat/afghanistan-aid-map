import pandas as pd

tab = pd.read_csv("province_table.csv")[["NAME_1","pop2027","poverty"]]
p = pd.read_csv("afghanistan_projects.csv")
print("Donors:", sorted(p["donor"].dropna().unique())[:15])

us = p[p["donor"].astype(str).str.contains("USA|United States|US ", case=False, regex=True)].copy()
print("US rows:", len(us), " even-split total (M):", round(us["comm_loc_evensplit"].sum()/1e6))

def cat(s):
    s = str(s).lower()
    if any(w in s for w in ["educ","health","water","sanit","social","population","reproductive"]):
        return "social"
    return "other"
us["cat"] = us["sector_name"].map(cat)
print(us.groupby("cat")["comm_loc_evensplit"].sum().div(1e6).round(0))
print(us.groupby("sector_name")["comm_loc_evensplit"].sum().div(1e6).round(0).sort_values(ascending=False).head(12))

pv = us.pivot_table(index="name_1", columns="cat", values="comm_loc_evensplit", aggfunc="sum", fill_value=0).reset_index()
t = tab.merge(pv, left_on="NAME_1", right_on="name_1", how="left").fillna(0)
t["social_pp"] = t["social"] / t["pop2027"]
t["other_pp"] = t["other"] / t["pop2027"]
print(t[["NAME_1","poverty","social_pp","other_pp"]].sort_values("social_pp", ascending=False).round(1).to_string(index=False))
print(t[["poverty","social_pp","other_pp"]].corr(method="spearman").round(2))
