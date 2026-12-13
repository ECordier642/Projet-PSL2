# 0 - Preparation espace de travail ----
# Packages ----
### pip install pandas
### pip install geopandas

import pandas as pd
import geopandas as gpd #cartographie
import matplotlib.pyplot as plt #"graphes"
import urllib.request # pour ouvir des pages internets
#import plotly.express as px # permet de faire de graphiques mais ouvre dans une fenêtre internet => non retenu pour la suite du projet
import openpyxl #ouverture fichier excel
import statistics # calc stats : moyenne ...
import numpy as np
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
from scipy.interpolate import NearestNDInterpolator # permet de faire l'interplation
from matplotlib.colors import ListedColormap # 

# Import dataset : fichier excel 
df_wolf_microsat = pd.read_excel("wolf_microsatellite_genotypes_CentralEurope(1).xlsx",sheet_name="wolves_CentralEurope", header = [0])
print(df_wolf_microsat.head(5)) # print obligatoire pour afficher les résultats
# Nb : python ne comprend pas les cellules fusionnees; elles ont ete defusionnees manuellement sur excel en amont
print(df_wolf_microsat.iloc[:,:].dtypes) # permet de donner la classe de chaque colonne

pd.set_option('display.max_columns', None)
# cree dataframe qui contient des objets geographiques
gdf = gpd.GeoDataFrame(
     df_wolf_microsat,
     geometry=gpd.points_from_xy(df_wolf_microsat["coord_x1"], df_wolf_microsat["coord_y1"]), # récupère les coordonnées des individus
     crs="EPSG:3035",  # Système géodésique ETRS89-LAEA (correspondant à l'Europe)
)

# il faudrait récupérer les limites de la zone d'étude
# pays = ["Poland", "Lithuania", "Slovakia", "Belarus", "Ukraine"]
# fig = px.choropleth(
#     locations=pays,
#     locationmode="country names",
#     scope="europe",
#     title="Pologne, Lituanie, Slovaquie et Biélorussie",
# )
# fig.update_geos(fitbounds="locations", visible=False)
# fig.show()
# Fonctionne montre l'image sur une page internet mais du coup pas ce qu'il y a de pluis pratique

# Autre méthode (retenue):
# Télécharger le fichier ZIP de Natural Earth
parties = [
    "https:/",
    "naciscdn.org",
    "naturalearth",
    "10m",
    "cultural",
    "ne_10m_admin_0_countries.zip",
]
# Obligé d'importer le lien url par parties pour outrepasser la sécurité de mon ordinateur
url = "/".join(parties) # met un / entre chaque parties

urllib.request.urlretrieve(url, "pays.zip") # pour ouvrir une page internet et enregistrer en local la page dans pay.zip

world = gpd.read_file("pays.zip") # récupérer la carte du monde
pays_cibles = ["Poland", "Lithuania", "Slovakia", "Belarus", "Ukraine"] # sélectionner les pays que l'on veut
carte_pays = world[world["ADMIN"].isin(pays_cibles)] # isin sert à filtrer et sélectionner des données dans un dataframe

# Faire une figure des pays étudiés
fig, ax = plt.subplots(figsize=(8, 8))
carte_pays.plot(ax=ax, color="#e8ecef", edgecolor="black", linewidth=1) # pays en blanc avec un contour noir
plt.title("Pologne, Lituanie, Slovaquie,  Biélorussie et Ukraine") # titre
plt.show()

# Faire apparaitre la position des loups sur la carte
ax = gdf.plot(color='red') # couleur des points en rouge
carte_pays.plot(ax=ax, color="#e8ecef00", edgecolor="black", linewidth=1) # couleur de la carte transparente
plt.title("Pologne, Lituanie, Slovaquie, Biélorussie et Ukraine")
plt.show()

#Afficher des ligne ou colonnes du tableau pour selectionner ----
# Filtrer les lignes ou region = WPL I
Wpl_li = df_wolf_microsat [ df_wolf_microsat ['region'] == "WPL I"] # selectionner les lignes dont la region est WPLI (west Pologne partie I) et les stocker dans un nouveu dataframe
print(Wpl_li) # afficher le nouveau df pour verifier
#voir le masque boolean
print ("masque booleen") 
print (df_wolf_microsat ['region'] == "WPL I") # affiche vrai ou faux sur la region, sur le df initial
print ("tentative indexation")

#Moyenne pour REGION WPL I 
print ("                        ")
print (" Cas où k=3") # k=3 correspond a une separation de l'ensemble des genotypes de la pop en 3 clusters
print(Wpl_li.iloc[ : , 31])#colonne de la region
print (Wpl_li.iloc [ : , 32:35]) # colonnes de la proba du cluster pour k = 3 (toutes lignes), col 32 a 34 (ecrit jusqu'a 35 car python exclu la borne superieure de l'intervalle)
print (Wpl_li.iloc [1:2 , 32:35 ]) # col proba cluster k3 (ligne1)
print ("                ")

## calculer la moyenne des proba de cluster dans chaque region
mean_Wpl_c1_k3 = statistics.mean (Wpl_li.iloc [ : , 32]) # proba que l'ind soit dans le cluster 1 (pour k = 3)(indexer avec numero de colonne)
print ("mean_Wpl_c1_k3 = ", mean_Wpl_c1_k3 )
mean_Wpl_c2_k3 = statistics.mean (Wpl_li.iloc [ : , 33]) # proba cluster 2
mean_Wpl_c3_k3 = statistics.mean (Wpl_li.iloc [ : , 34]) # proba cluster 3 
print("mean_Wpl pour cluster 1, 2, 3 respectivement dans le cas où k=3 : ", mean_Wpl_c1_k3, mean_Wpl_c2_k3, mean_Wpl_c3_k3 ) # afficher les 3 moyennes pour WPL I

## test pour piechart ----
print("avant le piechart")
labels_cluster_k3_wpl1 = ["cluster1_k3" , "cluster2_k3" , "cluster3_k3"] # creee un vecteur pour les etiquettes du diagramme circulaire/cammembert
# values_cluster_k3 = [Wpl_li.iloc [ 2 , 32:35 ]]
# print (labels_cluster_k3, values_cluster_k3)
plt.pie (x = (mean_Wpl_c1_k3, mean_Wpl_c2_k3, mean_Wpl_c3_k3), labels = labels_cluster_k3_wpl1) # creer le diagramme circulaire
plt.title ("Pie chart des probabilités par cluster pour k=3, Region WPL I") #v ajoute un titre au diagramme
plt.show() # affiche le diagramme

#cas avec 5 clusters
print ("                    ")
print ("cas avec 5 cluster pour region WPL I")

# Observer les colonnes qui m'interesse pour les calculs/plots a venirs
print ("proba dêtre en cluster 1 avec k=5")
print ("crochets simples", type( df_wolf_microsat ["cluster1_k5"]), df_wolf_microsat ["cluster1_k5"]) #colonne de proba que le sample soit en cluster 1 (dans le cas ou k=5) : sortie en format panda.Series

print ("     ") # plus facile pour lire dans le terminal
print ("crochets doubles ", type ( df_wolf_microsat [ ["cluster1_k5"] ] ), df_wolf_microsat[ ["cluster1_k5"] ]) #idem, mais format panda.dataframe
print ("                            ")
print(df_wolf_microsat[ ["region"]]) # affiche le resume de la liste des regions du df 

## calculer la moyenne des proba de cluster dans chaque region pour k=5
mean_Wpl_c1_k5 = statistics.mean (Wpl_li.iloc [ : , 35]) # calcule la moyenne pour WPL I de la probabilite d'appartenir au cluster 1 quand k=5
# statistics.mean (Wpl_li.iloc[, : 'cluster1_k3']) 
print ("mean_Wpl_c1_k5 = ", mean_Wpl_c1_k5 )
mean_Wpl_c2_k5 = statistics.mean (Wpl_li.iloc [ : , 36]) # cluster 2
mean_Wpl_c3_k5 = statistics.mean (Wpl_li.iloc [ : , 37]) # cluster 3
mean_Wpl_c4_k5 = statistics.mean (Wpl_li.iloc [ : , 38]) # cluster 4
mean_Wpl_c5_k5 = statistics.mean (Wpl_li.iloc [ : , 39]) # cluster 5

print("mean_Wpl pour cluster 1, 2, 3, 4, 5, respectivement dans le cas où k=5 : ", mean_Wpl_c1_k5, mean_Wpl_c2_k5, mean_Wpl_c3_k5, mean_Wpl_c4_k5, mean_Wpl_c4_k5 ) # afficher les valeurs moyennes pour les 5 clusters
print("avant le piechart")
labels_cluster_k5_wpl = ["cluster1_k5" , "cluster2_k5" , "cluster3_k5", "cluster4_k5", "cluster5_k5" ]
plt.pie (x = (mean_Wpl_c1_k5, mean_Wpl_c2_k5, mean_Wpl_c3_k5, mean_Wpl_c4_k5, mean_Wpl_c4_k5), labels = labels_cluster_k5_wpl) # creer le diagramme circulaire 
plt.title ("Pie chart des probabilités par cluster pour k=5, Region WPL I") # ajout titre
plt.show() # afficher le diagramme

# Ensuite on veut faire une carte avec l'appartenance moyenne par régions
# On représentera les appartenances moyennes par région avec un pie chart
# On doit d'abord faire un tableau avec les génotypes moyens les plus probable par région et les coordonnées moyennes de chaque individus
# On pourrait faire comme avant et décider de le faire à la main mais on a choisi de le faire grâce à une boucle pour gagner du temps
print("TEST MOYENNE GENOTYPES PAR REGION")
zone = [] # création du vecteur dans lequel on va stocker les valeurs issues de la boucle
# Faire les autres moyennes par régions
for i in df_wolf_microsat ['region'].unique(): # pour chaque région différente
   dz_zone = df_wolf_microsat[df_wolf_microsat['region'] == i]
  # On stocke les résultats de la région dans un dictionnaire
   zone.append({
      'region': i,
      'mean_region_c1_k3': dz_zone.iloc[:, 32].mean(), # moyenne de la colonne 32 pour la région ciblée
      'mean_region_c2_k3': dz_zone.iloc[:, 33].mean(),
      'mean_region_c3_k3': dz_zone.iloc[:, 34].mean(),
      'mean_coord_X': dz_zone.iloc[:,29].mean(),
      'mean_coord_Y': dz_zone.iloc[:,30].mean(),
      'mean_region_c1_k5': dz_zone.iloc[:, 35].mean(),
      'mean_region_c2_k5': dz_zone.iloc[:, 36].mean(),
      'mean_region_c3_k5': dz_zone.iloc[:, 37].mean(),
      'mean_region_c4_k5': dz_zone.iloc[:, 38].mean(),
      'mean_region_c5_k5': dz_zone.iloc[:, 39].mean(),
  })
df_zone = pd.DataFrame(zone) # transformation en dataframe
print(df_zone) # affichage

# Figure et axe principal de la carte
fig, ax = plt.subplots(figsize=(10, 10))

# Fond de carte
carte_pays.plot(ax=ax, color="#f4f4f4", edgecolor="black", linewidth=1)

# Couleurs fixes pour que tous les camemberts partagent la même légende
couleurs = ["#1f77b4", "#ff7f0e", "#2ca02c"]

labels_cluster_k3 = ["cluster1_k3" , "cluster2_k3" , "cluster3_k3"]
labels_cluster_k5 = ["cluster1_k5" , "cluster2_k5" , "cluster3_k5", "cluster4_k5", "cluster5_k5" ]
# Boucle pour dessiner chaque pie chart sur la carte
print("zone selectionnees pour carto",df_zone.iloc[:11,0]) # vérifier qu'on exclue bien les putative disperseurs
for idx,reg in df_zone.iloc[:11,:].iterrows(): # on ne veut pas prendre le diagramme des putative disperseurs, iterrows permet d'accéder aux colonnes via reg
  # Créer un mini-cadre (0.8 pouce x 0.8 pouce) centré sur (x, y)
  ax_pie = inset_axes(
      ax,
      width=0.8,
      height=0.8,
      loc="center",
      bbox_to_anchor=(reg.iloc[4], reg.iloc[5]), # Donne la position sur laquelle on veut créer le graph
      bbox_transform=ax.transData,  # Aligne la position sur les coordonnées de la carte
      borderpad=0,
  )

  # Dessiner le pie chart dans ce mini-cadre
  wedges, _ = ax_pie.pie(
      reg[["mean_region_c1_k3","mean_region_c2_k3","mean_region_c3_k3"]],
      colors=couleurs, # récupère le vecteur couleur où on a du bleu, du orange egt du vert
      wedgeprops={
          "edgecolor": "white", # couleur des bordures, blanc car plus lisible
          "linewidth": 0.5, # épaisseur de la ligne
      },
  )

# Ajouter une légende en utilisant les parts du dernier camembert tracé
ax.legend(
    wedges, # pie chart cree precedemment
    labels_cluster_k3,
    title="Clusters (k=3)",
    loc="lower left",
    frameon=True, # cadre legende
)

ax.set_title("Probabilités par cluster (k=3) - Pologne, Lituanie, Slovaquie ,  Biélorussie et Ukraine")
plt.show()

# Maintenant pour K=5
fig2, bx = plt.subplots(figsize=(10, 10))
carte_pays.plot(ax=bx, color="#e8ecef00", edgecolor="black", linewidth=1)
bx.set_xlim(ax.get_xlim())  # garde exactement le même cadrage que ax
bx.set_ylim(ax.get_ylim())

couleurs_k5 = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]

# Boucle pour dessiner chaque pie chart sur la carte
for idx, reg in df_zone.iloc[:11,:].iterrows():
  bx_pie = inset_axes(
      bx,
      width=0.8,
      height=0.8,
      loc="center",
      bbox_to_anchor=(reg.iloc[4], reg.iloc[5]),
      bbox_transform=bx.transData,  # Aligne la position sur les coordonnées de la carte
      borderpad=0,
  )
  wedges  , _ = bx_pie.pie(
      reg[["mean_region_c1_k5","mean_region_c2_k5","mean_region_c3_k5","mean_region_c4_k5","mean_region_c5_k5"]],
      colors=couleurs_k5,
      wedgeprops={
          "edgecolor": "white",
          "linewidth": 0.5,
      },
  )

bx.legend(
    wedges,
    labels_cluster_k5,
    title="Clusters (k=5)",
    loc="lower left",
    frameon=True,
)
bx.set_title("Probabilités par cluster (k=5) - Pologne, Lituanie, Slovaquie,  Biélorussie (et Ukraine)")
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
# Wpl2_li = df_wolf_microsat [ df_wolf_microsat ['region'] == "WPL II"]
# print(Wpl_li2)
# #voir le masque boolean
# print ("masque booleen") 
# print (df_wolf_microsat ['region'] == "WPL I")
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

### PARTIE INTERPOLATION
from scipy.interpolate import interp2d
# Comme pour les carto précédentes on ne veut pas prendre les putatives disperseurs
sansputative = df_wolf_microsat[df_wolf_microsat['region'] != "putative disperser"]
print("colonnes de proba")
print(sansputative.iloc[:, 32:35])
# ensuite créer une colonne qui ne comprend que la valeur catégorielle la plus probable d'appartenance à un groupe
val = sansputative.iloc[:, 32:35].idxmax(axis=1)

# associer le vecteur val au tableau
sansputative["val"] = val
print(sansputative)

# Faire un graph pour visualiser la position des loups selon leur genotype
positions_genotype = gpd.GeoDataFrame(
     sansputative,
     geometry=gpd.points_from_xy(sansputative["coord_x1"], sansputative["coord_y1"]),
     crs="EPSG:3035",  # Système géodésique ETRS89-LAEA
)
couleurs = ["#1f77b4", "#ff7f0e", "#2ca02c"]
cmap = ListedColormap(couleurs)

# Fond de carte
fig, ax = plt.subplots(figsize=(10, 8))
carte_pays.plot(
    ax=ax,
    color="#e8ecef",
    edgecolor="black",
    linewidth=1
)

# Points par génotype par-dessus
positions_genotype.plot(
    ax=ax,
    column="val",         
    cmap=cmap,           
    categorical=True,    
    legend=True,          
    markersize=25,        
    alpha=0.8             # transparence pour voir les points qui se chevauchent
)

plt.title("Pologne, Lituanie, Slovaquie, Biélorussie et Ukraine")
plt.show()

# Maintenant créer une matrice avec x et y
# Garder toutes les lignes valides sans aucun regroupement
df_complet = sansputative.dropna(subset=["coord_x1", "coord_y1", "val"]).copy()

# Ajouter un micro-décalage uniquement aux points en doublon pour éviter l'écrasement
doublons = df_complet.duplicated(subset=["coord_x1", "coord_y1"], keep=False)
echelle_x = (df_complet["coord_x1"].max() - df_complet["coord_x1"].min()) * 0.002
echelle_y = (df_complet["coord_y1"].max() - df_complet["coord_y1"].min()) * 0.002

np.random.seed(42)  # Pour garder toujours le même rendu
df_complet.loc[doublons, "coord_x1"] += np.random.uniform(-echelle_x, echelle_x, doublons.sum())
df_complet.loc[doublons, "coord_y1"] += np.random.uniform(-echelle_y, echelle_y, doublons.sum())

# Extraire tous les points
points_connus = df_complet[["coord_x1", "coord_y1"]].to_numpy(dtype=float)
categories, codes_connus = np.unique(df_complet["val"], return_inverse=True)

# Créer une grille fine sur toute la zone d'étude
resolution = 500
x_grille = np.linspace(points_connus[:, 0].min(), points_connus[:, 0].max(), resolution)
y_grille = np.linspace(points_connus[:, 1].min(), points_connus[:, 1].max(), resolution)
X_fin, Y_fin = np.meshgrid(x_grille, y_grille)

# Interpoler et tracer
interpolateur = NearestNDInterpolator(points_connus, codes_connus)
Z_fin = interpolateur(X_fin, Y_fin)

fig, ax = plt.subplots(figsize=(8, 6))
carte_pays.plot(ax=ax, color="#f4f4f4", edgecolor="black", linewidth=1)
cmap = ListedColormap(couleurs)

grille_points = gpd.GeoDataFrame(
    geometry=gpd.points_from_xy(X_fin.ravel(), Y_fin.ravel()),
    crs=carte_pays.crs  # Même système de coordonnées que votre carte
)

# Mettre uniquement les points situés à l'intérieur des pays
points_dans_pays = gpd.sjoin(grille_points, carte_pays, predicate="within")

# Créer un masque 2D
masque_terre = np.zeros(X_fin.size, dtype=bool)
masque_terre[points_dans_pays.index] = True
masque_terre = masque_terre.reshape(X_fin.shape)

# Remplacer l'extérieur des pays par NaN (sera affiché en transparent)
Z_masque = np.where(masque_terre, Z_fin, np.nan)

# Tracer la carte découpée + les contours par-dessus
fig, ax = plt.subplots(figsize=(10, 8))

im = ax.pcolormesh(
    X_fin, Y_fin, Z_masque,
    cmap=cmap,
    vmin=-0.5,
    vmax=len(couleurs) - 0.5,
    shading="auto"
)

# Tracer les frontières des pays par-dessus
carte_pays.boundary.plot(ax=ax, color="black", linewidth=0.8)

# Cadrer exactement sur les limites de votre fond de carte
minx, miny, maxx, maxy = carte_pays.total_bounds
ax.set_xlim(minx, maxx)
ax.set_ylim(miny, maxy)

cbar = plt.colorbar(im, ax=ax, ticks=range(len(categories)))
cbar.ax.set_yticklabels(categories)
plt.show()