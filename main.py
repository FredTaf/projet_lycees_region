from stats import (
    code_region,
    compte,
    ecart,
    ips_taux_secteur,
    l_privees,
    l_publics,
    mentions_par_tranche,
    stats_par_secteur,
    verif,
)

# Identifie que le code région soit bien le même dans les deux fichiers
code_ips, code_res = code_region("PROVENCE-ALPES-COTE D'AZUR")
print(f"Code région (IPS) : {code_ips}")
print(f"Code région (Résultats) : {code_res}")

# Affiche les valeurs manquantes par colonne.
print("Nombre de valeurs manquantes par colonne après le merge :")
print(verif())

# Ajout de stats manquantes après verifs de la matinée
stats_par_secteur()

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
