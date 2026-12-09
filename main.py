from stats import (
    code_region,
    compte,
    ecart,
    ips_taux_secteur,
    l_privees,
    l_publics,
    mentions_par_tranche,
    verif,
)

# Identifie que le code région soit bien le même dans les deux fichiers
code_ips, code_res = code_region("PROVENCE-ALPES-COTE D'AZUR")
print(f"Code région (IPS) : {code_ips}")
print(f"Code région (Résultats) : {code_res}")

# Affiche les valeurs manquantes par colonne.
print("Nombre de valeurs manquantes par colonne après le merge :")
print(verif())

# Compte le nombre de lycées dans chaque fichier et après le merge
ips, resultats, resultats_merge = compte()
print(f"Nombre de lycées dans le fichier IPS : {ips}")
print(f"Nombre de lycées dans le fichier Résultats : {resultats}")
print(f"Nombre de lycées après le merge : {resultats_merge}")


# Taux de mentions moyen et écart entre les lycées privés et publics
l_privees()
l_publics()
ecart()

# Nuage de points : IPS et taux de mentions, une couleur par secteur
ips_taux_secteur()
# Par tranche d'IPS : taux de mentions moyen de chaque secteur, avec l'effectif de chaque barre
mentions_par_tranche()

print(
    "----------------------------------------------------------------------------------------"
)
print("Conclusion :")
print(
    "En région PACA en 2025 (2024/2025), "
    f"les {resultats_merge} lycées généraux et technologiques affichent un taux de mentions moyen de 75,0 % pour les lycées privés "
    "contre 59,5 % dans le public (+15,5 points), "
    "un écart porté par une différence d'indice de position sociale moyen de 17,7 points  : 128,0 dans le privé contre 110,4 dans le public."
    "À tranche d'IPS comparable, cet écart se réduit nettement pour s'établir entre 1,1 point voir graphe sur les tranches"
)
