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
df_wolf_microsat = pd.read_excel("wolf_microsatellite_genotypes_CentralEurope.xlsx",sheet_name="wolves_CentralEurope", header = [0])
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


# voir pour aussi colorier selon categorie (pour nous une couleur par genotype)
#stations.head(2)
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
values_cluster_k5 = [Wpl_li.iloc [ 2 , 32:35 ]]
print (labels_cluster, values_cluster)
plt.pie (x = (mean_Wpl_c1_k5, mean_Wpl_c2_k5, mean_Wpl_c3_k5, mean_Wpl_c4_k5, mean_Wpl_c4_k5), labels = labels_cluster_k5)
plt.title ("Pie chart des probabilités par cluster pour k=5, Region WPL I")
plt.show()


###On verifie que les colonnes (numeros selectionnes) correspondent bien aux proba pour 5 cluster
print ("test du commit cammenbert")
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

##REGION
# Filtrer les lignes ou region = WPL I
# Wpl_li = df_wolf_microsat [ df_wolf_microsat ['region'] == "WPL I"]
# print(Wpl_li)
# #voir le masque boolean
# print ("masque booleen") 
# print (df_wolf_microsat ['region'] == "WPL I")
# print ("tentative indexation")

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
#WPL I, WPL II, NWPL, VRV, CentrPL, NEPL I, NEPL II, LT, BY-UA, SEPL, CarpMTS, putative disperser




print (df_wolf_microsat['region'])


##################################################################
######EN COURS : FAIRE LES PIECHART DES REGIONS SUIVANTES
# #Moyenne pour REGION WPL II # WPL II
Wpl2_li = df_wolf_microsat [ df_wolf_microsat ['region'] == "WPL II"]
print(Wpl_li2)
#voir le masque boolean
print ("masque booleen") 
print (df_wolf_microsat ['region'] == "WPL I")
# print ("                        ")
# print (" Cas où k=3")
# print(Wpl_li.iloc[ : , 31])#colonne de la region
# print (Wpl_li.iloc [ : , 32:35]) # colonnes de la proba du cluster pour k = 3 (toutes lignes)
# print (Wpl_li.iloc [1:2 , 32:35 ]) # col proba cluster k3 (ligne1)
# print("test !!")

# ## calculer la moyenne des proba de cluster dans chaque region
# mean_Wpl_c1_k3 = statistics.mean (Wpl_li.iloc [ : , 32])
# # statistics.mean (Wpl_li.iloc['cluster1_k3'])
# print ("mean_Wpl_c1_k3 = ", mean_Wpl_c1_k3 )
# mean_Wpl_c2_k3 = statistics.mean (Wpl_li.iloc [ : , 33])
# mean_Wpl_c3_k3 = statistics.mean (Wpl_li.iloc [ : , 34])

# print("mean_Wpl pour cluster 1, 2, 3 respectivement dans le cas où k=3 : ", mean_Wpl_c1_k3, mean_Wpl_c2_k3, mean_Wpl_c3_k3 )
# ## test pour piechart ----
# import matplotlib.pyplot as plt 
# print("avant le piechart")
# labels_cluster = ["cluster1_k3" , "cluster2_k3" , "cluster3_k3"]
# values_cluster = [Wpl_li.iloc [ 2 , 32:35 ]]
# print (labels_cluster, values_cluster)
# plt.pie (x = (mean_Wpl_c1_k3, mean_Wpl_c2_k3, mean_Wpl_c3_k3), labels = labels_cluster)
# plt.title ("Pie chart des probabilités par cluster pour k=3, Region WPL I")
# plt.show()

