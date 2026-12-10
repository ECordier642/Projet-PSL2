import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import urllib.request

df = pd.read_excel("wolf_microsatellite_genotypes_CentralEurope.xlsx",sheet_name="wolves_CentralEurope")
pd.set_option('display.max_columns', None)
print(df.head(5)) # print obligatoire pour afficher les résultats
# python ne comprend pas les cellules fusionnées

# df = pd.read_excel("wolf_microsatellite_genotypes_CentralEurope.xlsx",sheet_name="sans_fusion")
# pd.set_option('display.max_columns', None)
# print(df.head(5))
# gdf = gpd.GeoDataFrame(
#     df,
#     geometry=gpd.points_from_xy(df["x1"], df["y1"]),
#     crs="EPSG:4326",  # Système standard GPS (WGS 84)
# )

# il faudrait récupérer les limites de la zone d'étude
import plotly.express as px

pays = ["Poland", "Lithuania", "Slovakia", "Belarus"]
fig = px.choropleth(
    locations=pays,
    locationmode="country names",
    scope="europe",
    title="Pologne, Lituanie, Slovaquie et Biélorussie",
)
fig.update_geos(fitbounds="locations", visible=False)
fig.show()
# Fonctionne montre l'image sur une page internet
# mais du coup pas ce qu'il y a de pluis pratique

# 1. Télécharger le fichier ZIP de Natural Earth (échelle 1:10m)
url = "https://naciscdn.org"
urllib.request.urlretrieve(url, "pays.zip")

# 2. Lire le fichier téléchargé et filtrer les 4 pays
world = gpd.read_file("pays.zip")
pays_cibles = ["Poland", "Lithuania", "Slovakia", "Belarus"]
carte_pays = world[world["ADMIN"].isin(pays_cibles)]

# 3. Afficher la carte
fig, ax = plt.subplots(figsize=(8, 8))
carte_pays.plot(ax=ax, color="#e8ecef", edgecolor="black", linewidth=1)

plt.title("Pologne, Lituanie, Slovaquie et Biélorussie")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.savefig("ma_carte.png", dpi=300, bbox_inches="tight")

# utiliser le centre géométrique de la zone d'étude pour centrer la carte
#minx, miny, maxx, maxy = departements_hexagone.total_bounds
#center = [(miny + maxy) / 2, (minx + maxx) / 2]

# faire apparaitre des données de ponctuelles
#import geopandas as gpd

#velib_data = "https://opendata.paris.fr/explore/dataset/velib-emplacement-des-stations/download/?format=geojson&timezone=Europe/Berlin&lang=fr"
#stations = gpd.read_file(velib_data)

#stations.head(2)
# voir pour aussi colorier selon catégorie (pour nous une couleur par génotype)




