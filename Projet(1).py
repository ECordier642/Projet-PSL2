# 0 - Preparation espace de travail ----
# Packages ----
### pip install pandas
### pip install geopandas

import pandas as pd
import geopandas as gpd #cartographie
import matplotlib.pyplot as plt #"graphes"
import urllib.request
import plotly.express as px
import openpyxl #ouverture fichier excel
import statistics # calc stats : moyenne ...
#to update : 
# python.exe -m pip install --upgrade pip

# Import dataset : fichier excel 
df_wolf_microsat = pd.read_excel("wolf_microsatellite_genotypes_CentralEurope(1).xlsx",sheet_name="wolves_CentralEurope", header = [0])
pd.set_option('display.max_columns', None)
print(df_wolf_microsat.head(5)) # print obligatoire pour afficher les résultats
# Nb : python ne comprend pas les cellules fusionnees; elles ont ete defusionnees manuellement sur excel en amont

pd.set_option('display.max_columns', None)
print(df_wolf_microsat.head(5))
gdf = gpd.GeoDataFrame(
     df_wolf_microsat,
     geometry=gpd.points_from_xy(df_wolf_microsat["coord_x1"], df_wolf_microsat["coord_y1"]),
     crs="EPSG:3035",  # Système géodésique ETRS89-LAEA
)


# il faudrait récupérer les limites de la zone d'étude
# import plotly.express as px

# pays = ["Poland", "Lithuania", "Slovakia", "Belarus"]
# fig = px.choropleth(
#     locations=pays,
#     locationmode="country names",
#     scope="europe",
#     title="Pologne, Lituanie, Slovaquie et Biélorussie",
# )
# fig.update_geos(fitbounds="locations", visible=False)
# fig.show()
# Fonctionne montre l'image sur une page internet
# mais du coup pas ce qu'il y a de pluis pratique

# Afficher la carte -----
# 1. Télécharger le fichier ZIP de Natural Earth (échelle 1:10m)
# URL complète et exacte
parties = [
    "https:/",
    "naciscdn.org",
    "naturalearth",
    "10m",
    "cultural",
    "ne_10m_admin_0_countries.zip",
]
url = "/".join(parties)

urllib.request.urlretrieve(url, "pays.zip")

world = gpd.read_file("pays.zip")
pays_cibles = ["Poland", "Lithuania", "Slovakia", "Belarus", "Ukraine"]
carte_pays = world[world["ADMIN"].isin(pays_cibles)]

fig, ax = plt.subplots(figsize=(8, 8))
carte_pays.plot(ax=ax, color="#e8ecef", edgecolor="black", linewidth=1)
plt.title("Pologne, Lituanie, Slovaquie et Biélorussie")
plt.show()


# utiliser le centre géométrique de la zone d'étude pour centrer la carte
# minx, miny, maxx, maxy = departements_hexagone.total_bounds
# center = [(miny + maxy) / 2, (minx + maxx) / 2]

# faire apparaitre des données de ponctuelles

ax = gdf.plot(color='red')
carte_pays.plot(ax=ax, color="#e8ecef00", edgecolor="black", linewidth=1) # couleur transparente
plt.title("Pologne, Lituanie, Slovaquie et Biélorussie")
plt.show()


# voir pour aussi mettre un camember de la probabilité d'appartenance à un cluster (pour K3 et K5)
# mettre 1 camember par région (moyenne de proba d'appartenance à un cluster)
# ne pas mettre la region putative breeder qui sont des loups solitaires, biaiserait les analyses
# utiliser un fond de carte matplotlib et placer des diagrammes circulaires sur une autre carte avec Geopanda
# combiner les deux



#Afficher des ligne ou colonnes du tableau pour selectionner ----

print ("proba dêtre en cluster 1 avec k=5")
print ("crochets simples", type( df_wolf_microsat ["cluster1_k5"]), df_wolf_microsat ["cluster1_k5"]) #colonne de proba que le sample soit en cluster 1 (dans le cas ou k=5)

print ("     ")
print ("crochets doubles ", type ( df_wolf_microsat [ ["cluster1_k5"] ] ), df_wolf_microsat[ ["cluster1_k5"] ])
print ("1ere ligne du data.frame")
print(df_wolf_microsat[ ["region"]])

# Filtrer les lignes ou region = WPL I
Wpl_li = df_wolf_microsat [ df_wolf_microsat ['region'] == "WPL I"]
print(Wpl_li)
#voir le masque boolean
print ("masque booleen") 
print (df_wolf_microsat ['region'] == "WPL I")
print ("tentative indexation")

#Moyenne pour REGION WPL I 
print ("                        ")
print (" Cas où k=3")
print(Wpl_li.iloc[ : , 31])#colonne de la region
print (Wpl_li.iloc [ : , 32:35]) # colonnes de la proba du cluster pour k = 3 (toutes lignes)
print (Wpl_li.iloc [1:2 , 32:35 ]) # col proba cluster k3 (ligne1)
print("test !!")

## calculer la moyenne des proba de cluster dans chaque region
mean_Wpl_c1_k3 = statistics.mean (Wpl_li.iloc [ : , 32])
# statistics.mean (Wpl_li.iloc['cluster1_k3'])
print ("mean_Wpl_c1_k3 = ", mean_Wpl_c1_k3 )
mean_Wpl_c2_k3 = statistics.mean (Wpl_li.iloc [ : , 33])
mean_Wpl_c3_k3 = statistics.mean (Wpl_li.iloc [ : , 34])

print("mean_Wpl pour cluster 1, 2, 3 respectivement dans le cas où k=3 : ", mean_Wpl_c1_k3, mean_Wpl_c2_k3, mean_Wpl_c3_k3 )
## test pour piechart ----
import matplotlib.pyplot as plt 
print("avant le piechart")
labels_cluster = ["cluster1_k3" , "cluster2_k3" , "cluster3_k3"]
values_cluster = [Wpl_li.iloc [ 2 , 32:35 ]]
print (labels_cluster, values_cluster)
plt.pie (x = (mean_Wpl_c1_k3, mean_Wpl_c2_k3, mean_Wpl_c3_k3), labels = labels_cluster)
plt.title ("Pie chart des probabilités par cluster pour k=3, Region WPL I")
plt.show()

#cas avec 5 clusters
print ("                    ")
print ("cas avec 5 cluster pour region WPL I")

## calculer la moyenne des proba de cluster dans chaque region pour k=5
mean_Wpl_c1_k5 = statistics.mean (Wpl_li.iloc [ : , 35])
# statistics.mean (Wpl_li.iloc['cluster1_k3'])
print ("mean_Wpl_c1_k5 = ", mean_Wpl_c1_k5 )
mean_Wpl_c2_k5 = statistics.mean (Wpl_li.iloc [ : , 36])
mean_Wpl_c3_k5 = statistics.mean (Wpl_li.iloc [ : , 37])
mean_Wpl_c4_k5 = statistics.mean (Wpl_li.iloc [ : , 38])
mean_Wpl_c5_k5 = statistics.mean (Wpl_li.iloc [ : , 39])

print("mean_Wpl pour cluster 1, 2, 3, 4, 5, respectivement dans le cas où k=5 : ", mean_Wpl_c1_k5, mean_Wpl_c2_k5, mean_Wpl_c3_k5, mean_Wpl_c4_k5, mean_Wpl_c4_k5 )
print("avant le piechart")
labels_cluster_k5 = ["cluster1_k5" , "cluster2_k5" , "cluster3_k5", "cluster4_k5", "cluster5_k5" ]
values_cluster_k5 = [Wpl_li.iloc [ 2 , 35:39 ]]
print (labels_cluster, values_cluster)
plt.pie (x = (mean_Wpl_c1_k5, mean_Wpl_c2_k5, mean_Wpl_c3_k5, mean_Wpl_c4_k5, mean_Wpl_c4_k5), labels = labels_cluster_k5)
plt.title ("Pie chart des probabilités par cluster pour k=5, Region WPL I")
plt.show()



######EN COURS : FAIRE LES PIECHART DES PUTATIVE DISPERSERS
print("             ")
# #Moyenne pour putative disperser 
Pu_disp_li = df_wolf_microsat [ df_wolf_microsat ['region'] == "putative disperser"]

print(Pu_disp_li)
#voir le masque boolean
print ("masque booleen") 
print (df_wolf_microsat ['region'] == "putative disperser")
print ("                        ")
print (" Cas où k=3")
print(Pu_disp_li.iloc[ : , 31])#colonne de la region
print (Pu_disp_li.iloc [ : , 32:35]) # colonnes de la proba du cluster pour k = 3 (toutes lignes)
print (Pu_disp_li.iloc [1:2 , 32:35 ]) # col proba cluster k3 (ligne1)
print("test !!")

## calculer la moyenne des proba de cluster dans chaque region
mean_Pu_disp_c1_k3 = statistics.mean (Pu_disp_li.iloc [ : , 32])
# statistics.mean (Pu_disp_li.iloc['cluster1_k3'])
print ("mean_putative_disperser_c1_k3 = ", mean_Wpl_c1_k3 )
mean_Pu_disp_c2_k3 = statistics.mean (Pu_disp_li.iloc [ : , 33])
mean_Pu_disp_c3_k3 = statistics.mean (Pu_disp_li.iloc [ : , 34])
print("                     ")
print("Moyenne des proba putative disperser pour cluster 1, 2, 3 respectivement dans le cas où k=3 : ", mean_Pu_disp_c1_k3, mean_Pu_disp_c2_k3, mean_Pu_disp_c3_k3 )
## test pour piechart ----
import matplotlib.pyplot as plt 
print("avant le piechart")
labels_cluster_pu_disp = ["cluster1_k3" , "cluster2_k3" , "cluster3_k3"]
values_cluster_pu_disp = [mean_Pu_disp_c1_k3, mean_Pu_disp_c2_k3, mean_Pu_disp_c3_k3 ]
print (labels_cluster_pu_disp, values_cluster_pu_disp)
f1 = plt.figure(1) #pour afficher k3 et k5 de putative dispersers dans la meme fenetre graphique
plt.pie (x = (values_cluster_pu_disp), labels = labels_cluster_pu_disp)
plt.title ("Pie chart des probabilités par cluster pour k=3, Putative dispersers")
plt.show()
# plt.show()

#######################""
print ("colonnes de la proba du cluster pour k = 3 ( ligne 1)")
print (Pu_disp_li.iloc [ 1 , 32:35]) # colonnes de la proba du cluster pour k = 3 ( ligne 1 ), col 32 a 34 ( borne supereieure exclue de l'intervalle)
print ("                            ")
print ("col proba cluster k = 5 (ligne 1)")
print (Pu_disp_li.iloc [1 , 35:40 ]) # col proba cluster k = 5 (ligne1 ), colonne 35 a 39 

## calculer la moyenne des proba de cluster dans chaque region
mean_Pu_disp_c1_k5 = statistics.mean (Pu_disp_li.iloc [ :, 35])
# statistics.mean (Pu_disp_li.iloc['cluster1_k3'])
print ("mean_putative_disperser_c1_k3 = ", mean_Wpl_c1_k3 )
mean_Pu_disp_c2_k5 = statistics.mean (Pu_disp_li.iloc [ :,  36 ])
mean_Pu_disp_c3_k5 = statistics.mean (Pu_disp_li.iloc [ : , 37 ])
mean_Pu_disp_c4_k5 = statistics.mean (Pu_disp_li.iloc [ : , 38 ])
mean_Pu_disp_c5_k5 = statistics.mean (Pu_disp_li.iloc [ : , 39 ])

print("                     ")
print("Moyenne des proba putative disperser pour cluster 1, 2, 3, 4, 5, respectivement dans le cas où k=5 : ", mean_Pu_disp_c1_k5, mean_Pu_disp_c2_k5, mean_Pu_disp_c3_k5, mean_Pu_disp_c4_k5, mean_Pu_disp_c4_k5 )
## test pour piechart ----
import matplotlib.pyplot as plt 
print("avant le piechart")
labels_cluster_pu_disp_k5 = ["cluster1_k5" , "cluster2_k5" , "cluster3_k5", "cluster4_k5", "cluster5_k5"]
values_cluster_pu_disp_k5 = [mean_Pu_disp_c1_k5, mean_Pu_disp_c2_k5, mean_Pu_disp_c3_k5, mean_Pu_disp_c4_k5, mean_Pu_disp_c4_k5]
f2 = plt.figure(2)
plt.pie (x = (values_cluster_pu_disp_k5), labels = labels_cluster_pu_disp_k5)
plt.title ("Pie chart des probabilités par cluster pour k=5, Putative dispersers")
plt.show()
######################""


from mpl_toolkits.axes_grid1.inset_locator import inset_axes

print("TEST MOYENNE GENOTYPES PAR REGION")
zone = []
# Faire les autres moyennes par régions
for i in df_wolf_microsat ['region'].unique():
   dz_zone = df_wolf_microsat[df_wolf_microsat['region'] == i]
  # On stocke les résultats de la région dans un dictionnaire
   zone.append({
      'region': i,
      'mean_region_c1_k3': dz_zone.iloc[:, 32].mean(),
      'mean_region_c2_k3': dz_zone.iloc[:, 33].mean(),
      'mean_region_c3_k3': dz_zone.iloc[:, 34].mean(),
      'mean_coord_X': dz_zone.iloc[:,30].mean(),
      'mean_coord_Y': dz_zone.iloc[:,31].mean(),
  })
df_zone = pd.DataFrame(zone)
print(df_zone)
# 1. Préparer la figure et l'axe principal de la carte
fig, ax = plt.subplots(figsize=(10, 10))

# Tracer le fond de carte (Pologne, Lituanie, Slovaquie, Biélorussie)
carte_pays.plot(ax=ax, color="#f4f4f4", edgecolor="black", linewidth=1)

# 2. Vos données : coordonnées (x, y) et proportions pour chaque région
# Remplacez x et y par les coordonnées exactes de vos régions (dans le même CRS que carte_pays)
regions_data = [
    {
        "nom": "WPL I",
        "x": 21.0,  # Longitude (ou coordonnée X)
        "y": 52.2,  # Latitude (ou coordonnée Y)
        "valeurs": [
            mean_Wpl_c1_k5,
            mean_Wpl_c2_k5,
            mean_Wpl_c3_k5,
            mean_Wpl_c4_k5,
            mean_Wpl_c5_k5,
        ],
    },
    {
            "nom": "WPL I",
            "x": 21.0,  # Longitude (ou coordonnée X)
            "y": 52.2,  # Latitude (ou coordonnée Y)
            "valeurs": [
                mean_Wpl_c1_k5,
                mean_Wpl_c2_k5,
                mean_Wpl_c3_k5,
                mean_Wpl_c4_k5,
                mean_Wpl_c5_k5,
            ],
        },
    # Vous pouvez ajouter vos autres régions ici sur le même modèle :
    # {"nom": "Autre Region", "x": 24.0, "y": 55.0, "valeurs": [0.1, 0.2, 0.3, 0.2, 0.2]},
]

# Couleurs fixes pour que tous les camemberts partagent la même légende
couleurs = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]

# 3. Boucle pour dessiner chaque pie chart sur la carte
for reg in regions_data:
  # Créer un mini-cadre (0.8 pouce x 0.8 pouce) centré sur (x, y)
  ax_pie = inset_axes(
      ax,
      width=0.8,
      height=0.8,
      loc="center",
      bbox_to_anchor=(reg["x"], reg["y"]),
      bbox_transform=ax.transData,  # Aligne la position sur les coordonnées de la carte
      borderpad=0,
  )

  # Dessiner le pie chart dans ce mini-cadre
  wedges, _ = ax_pie.pie(
      reg["valeurs"],
      colors=couleurs,
      wedgeprops={
          "edgecolor": "white",
          "linewidth": 0.5,
      },  # Bordure blanche pour la lisibilité
  )

# 4. Ajouter une légende globale (en utilisant les parts du dernier camembert tracé)
ax.legend(
    wedges,
    labels_cluster_k5,
    title="Clusters (k=5)",
    loc="lower left",
    frameon=True,
)

ax.set_title("Probabilités par cluster (k=5) - Pologne, Lituanie, Slovaquie et Biélorussie")
plt.show()



###On verifie que les colonnes (numeros selectionnes) correspondent bien aux proba pour 5 cluster
print ("                ")
print ("crochets doubles")
print( Wpl_li.iloc [[ 35]] )#indexe la 35e ligne
print ("                ")
print ("crochets simples")
print( Wpl_li.iloc [: , 35] )#indexe la 35e colonne
print (Wpl_li.loc[:, 'cluster1_k5']) #indexe la colonne "cluster1_k5"
print ("Colonne 39 = cluster 5 pour k = 5")
print( Wpl_li.iloc [: , 39] )#indexe la 35e colonne
print (Wpl_li.loc[:, 'cluster5_k5']) #indexe la colonne "cluster1_k5"

#resume du dataset
# res = df_wolf_microsat.describe (include = 'object')#resume global des var categorielles + num
res = df_wolf_microsat['region'].value_counts #nombre de lignes pour chaque region
print(res)
res2 = df_wolf_microsat.astype ('object').describe
print(res2)

print("                 ")
description_WPL = Wpl_li.describe()
print("description_WPL",  description_WPL)#valeurs moyenne des proba cluster correspond bien a ce qu'on a calcule precedemment
print ("                    ")
print ("liste des regions") 
#REGIONS WPL I, WPL II, NWPL, VRV, CentrPL, NEPL I, NEPL II, LT, BY-UA, SEPL, CarpMTS, putative disperser

print (df_wolf_microsat['region'])


##################################################################
