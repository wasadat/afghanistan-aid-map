import pandas as pd

FILE = "GODAD_adm1.csv"
ids = ["gid_0", "gid_1", "name_0", "name_1", "year"]
header = pd.read_csv(FILE, nrows=0).columns
keep = ids + [c for c in header if c.endswith(("_comm", "_disb", "_projectscount"))]

pieces = []
for chunk in pd.read_csv(FILE, usecols=keep, chunksize=100_000):
    pieces.append(chunk[chunk["gid_0"] == "AFG"])

afg = pd.concat(pieces)
afg.to_csv("afghanistan_adm1.csv", index=False)

print(afg.shape)
print("years:", afg["year"].min(), "to", afg["year"].max())
print("provinces:", afg["name_1"].nunique())
