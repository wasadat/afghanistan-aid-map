import pandas as pd, geopandas as gpd
import matplotlib.pyplot as plt

gdf = gpd.read_file("gadm41_AFG_1.shp")
t = pd.read_csv("province_table.csv")[["NAME_1","poverty","us_pp"]]
gdf = gdf.merge(t, on="NAME_1", how="left")

fig, axes = plt.subplots(1, 2, figsize=(14, 7.5))
panels = [("us_pp","Blues","USD per person (2014)","US aid commitments per person, 1989-2023"),
          ("poverty","Reds","% below poverty line","Poverty rate, 2007/08")]
for ax,(col,cmap,title,head) in zip(axes, panels):
    gdf.plot(column=col, scheme="naturalbreaks", k=5, cmap=cmap, legend=True,
             legend_kwds={"loc":"lower right","title":title},
             edgecolor="white", linewidth=0.5, ax=ax, missing_kwds={"color":"lightgrey"})
    ax.set_title(head, fontsize=13); ax.axis("off")
fig.suptitle("Did US aid in Afghanistan go where people were poorest?", fontsize=16, y=0.97)
fig.text(0.5, 0.03,
  "Spearman correlation across 34 provinces: -0.02. Aid per person uses 2027 estimated population.\n"
  "Sources: GODAD (US projects only, a partial slice of US spending), World Bank NRVA 2007/08 provincial briefs, OCHA/HDX population estimates, GADM boundaries.",
  ha="center", fontsize=9, color="#444")
plt.tight_layout(rect=[0, 0.07, 1, 0.94])
plt.savefig("afghanistan_aid_vs_poverty.png", dpi=220)
print("saved afghanistan_aid_vs_poverty.png")
