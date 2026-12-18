# Where did US aid in Afghanistan go?

Mapped US aid commitments and poverty rates per province in Afghanistan. Data found no relationship. (Spearman correlation of -0.02 across 34 provinces). 

![US aid per person next to poverty rates by province](afghanistan_aid_vs_poverty.png)


## Data (download separately, not included because file size)

- GODAD (Geocoded Official Development Assistance Dataset), Zenodo record 16310140: `GODAD_adm1.csv` and `GODAD_projectlevel.csv`
- GADM 4.1 province boundaries, level 1 (`gadm41_AFG_1.shp` and its companion files): gadm.org
- Poverty rates: World Bank, Afghanistan Provincial Briefs (NRVA 2007/08)
- Population: OCHA / HDX, Afghanistan Estimated Population 2027 (`AFG_Estimated_Population_2027_DWG_202607_Admin1.csv`)

## How to run

Put the downloaded files in the same folder as the scripts, then run them in order with `py <script name>`:

1. `01_filter_adm1.py` filters the province panel to Afghanistan
2. `02_filter_projects.py` filters the project-level file to Afghanistan
3. `03_per_person_maps.py` merges aid, poverty and population, and prints the province table
4. `04_sector_check.py` splits US aid into social sectors (education, health, water) and everything else
5. `05_final_figure.py` makes the figure above

Requires Python with pandas, geopandas, mapclassify and matplotlib.

## Results

- US aid per person and poverty: correlation -0.02
- Social-sector aid per person and poverty: +0.16 (too small to tell apart from noise with 34 provinces)
- Kandahar got far more than any other province, about $216 per person. Several of the poorest provinces (Logar, Laghman, Kunar) got almost nothing in this data.

## Caveats

- GODAD is a partial slice of US spending, not the full total.
- Poverty rates are from a 2007/08 survey, population is a 2027 estimate, and aid spans 1989-2023, so the three are from different years.
- Poverty rates were typed in from the World Bank PDF and checked against it for 4 of 34 provinces.
- I left World Bank aid out of the main figure. Most of its provincial totals come from national programs split evenly across provinces, so they reflect how projects are coded more than where money went.
- This shows where aid went. It says nothing about whether aid worked.
