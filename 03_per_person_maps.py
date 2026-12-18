import pandas as pd, geopandas as gpd, re
import matplotlib.pyplot as plt

pov = {
 "Badakhshan":61.0,"Badghis":41.7,"Baghlan":18.0,"Balkh":60.3,"Bamyan":55.7,
 "Daykundi":43.4,"Farah":12.2,"Faryab":29.1,"Ghazni":19.0,"Ghor":44.2,
 "Helmand":8.9,"Herat":38.7,"Jawzjan":14.5,"Kabul":23.1,"Kandahar":22.8,
 "Kapisa":21.5,"Khost":47.9,"Kunar":62.0,"Kunduz":29.7,"Laghman":66.8,
 "Logar":75.0,"Nangarhar":33.0,"Nimroz":24.5,"Nuristan":49.8,"Paktika":76.1,
 "Paktya":60.6,"Panjshir":22.6,"Parwan":18.9,"Samangan":55.1,"Sar-i-Pul":24.7,
 "Takhar":36.6,"Uruzgan":40.8,"Wardak":59.9,"Zabul":37.4,
}
alias = {"hilmand":"helmand","hirat":"herat","nooristan":"nuristan","urozgan":"uruzgan",
         "panjsher":"panjshir","sarepul":"saripul","sarepol":"saripul","daikundi":"daykundi",
         "maidanwardak":"wardak","wardag":"wardak","paktia":"paktya","nimruz":"nimroz",
         "badghes":"badghis","day kundi":"daykundi"}
def key(s):
    k = re.sub(r"[^a-z]", "", str(s).lower())
    return alias.get(k, k)

gdf = gpd.read_file("gadm41_AFG_1.shp")
gdf["k"] = gdf["NAME_1"].map(key)

pdf = pd.DataFrame({"name":list(pov), "poverty":list(pov.values())})
pdf["k"] = pdf["name"].map(key)
gdf = gdf.merge(pdf[["k","poverty"]], on="k", how="left")

pop = pd.read_csv("AFG_Estimated_Population_2027_DWG_202607_Admin1.csv", thousands=",")
pop["k"] = pop["adm1_name"].map(key)
pop["pop2027"] = pop["Total Estimated Population 2027"]
pop = pop[["k","adm1_name","pop2027"]]
print("Pop rows not matching a GADM province:", pop[~pop["k"].isin(gdf["k"])]["adm1_name"].tolist())
gdf = gdf.merge(pop[["k","pop2027"]].drop_duplicates("k"), on="k", how="left")
print("GADM provinces with no poverty:", gdf[gdf["poverty"].isna()]["NAME_1"].tolist())
print("GADM provinces with no population:", gdf[gdf["pop2027"].isna()]["NAME_1"].tolist())

aid = pd.read_csv("afghanistan_adm1.csv")
tot = aid.groupby("gid_1")[["USA_comm","WB_comm"]].sum().reset_index()
gdf = gdf.merge(tot, left_on="GID_1", right_on="gid_1", how="left")
gdf["us_pp"] = gdf["USA_comm"] / gdf["pop2027"]
gdf["wb_pp"] = gdf["WB_comm"] / gdf["pop2027"]

out = gdf[["NAME_1","pop2027","poverty","us_pp","wb_pp"]].sort_values("us_pp", ascending=False)
print(out.round(1).to_string(index=False))
print(gdf[["poverty","us_pp","wb_pp"]].corr(method="spearman").round(2))
out.to_csv("province_table.csv", index=False)

fig, axes = plt.subplots(1, 3, figsize=(21, 7))
panels = [("us_pp","Blues","USD per person (2014)","US aid per person, 1989-2023"),
          ("wb_pp","Greens","USD per person (2014)","World Bank aid per person, 1989-2023"),
          ("poverty","Reds","% below poverty line","Poverty rate, 2007/08")]
for ax,(col,cmap,title,head) in zip(axes, panels):
    gdf.plot(column=col, scheme="naturalbreaks", k=5, cmap=cmap, legend=True,
             legend_kwds={"loc":"lower right","title":title},
             edgecolor="white", linewidth=0.5, ax=ax, missing_kwds={"color":"lightgrey"})
    ax.set_title(head); ax.axis("off")
plt.tight_layout()
plt.savefig("aid_per_person_vs_poverty.png", dpi=200)
print("saved aid_per_person_vs_poverty.png and province_table.csv")
