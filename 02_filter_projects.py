import pandas as pd

FILE = "GODAD_projectlevel.csv"
cols = ["project_id", "project_location_id", "donor", "gid_0", "name_1", "startyear",
        "closingyear", "title", "sector_name", "location_count", "precision_code",
        "comm", "comm_loc_evensplit", "disb"]

pieces = []
for chunk in pd.read_csv(FILE, usecols=cols, chunksize=100_000, encoding="latin-1"):
    pieces.append(chunk[chunk["gid_0"] == "AFG"])
afg = pd.concat(pieces)
afg.to_csv("afghanistan_projects.csv", index=False)

pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 55)

print(afg["donor"].value_counts().head(12).to_string())
print()

wb = afg[afg["donor"].str.contains("World Bank", case=False, na=False)]
print("World Bank rows:", len(wb), " unique projects:", wb["project_id"].nunique())
print("sum of comm over all rows (M):", round(wb["comm"].sum() / 1e6))
print("sum of comm_loc_evensplit (M):", round(wb["comm_loc_evensplit"].sum() / 1e6))
print("sum of comm, one row per project (M):", round(wb.drop_duplicates("project_id")["comm"].sum() / 1e6))
print()

top = wb.drop_duplicates("project_id").sort_values("comm", ascending=False).head(10)
top = top[["project_id", "title", "startyear", "location_count", "comm"]].copy()
top["comm"] = (top["comm"] / 1e6).round()
print("Top 10 World Bank projects (comm in million USD):")
print(top.to_string(index=False))
print()

for p in ["Uruzgan", "Kabul"]:
    sub = wb[wb["name_1"] == p].sort_values("comm_loc_evensplit", ascending=False).head(5)
    sub = sub[["title", "startyear", "location_count", "comm", "comm_loc_evensplit"]].copy()
    sub["comm"] = (sub["comm"] / 1e6).round(1)
    sub["comm_loc_evensplit"] = (sub["comm_loc_evensplit"] / 1e6).round(1)
    print(p, "- top projects:")
    print(sub.to_string(index=False))
    print()
