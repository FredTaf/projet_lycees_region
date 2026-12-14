from stats import (
    code_region,
    ecart,
    ips_taux_secteur,
    l_privees,
    l_publics,
    mentions_par_tranche,
    pub_priv,
    stats_par_secteur,
    verif,
    verif_jointure,
    verif_tranches_ips,
)

# Identifie que le code région soit bien le même dans les deux fichiers
code_ips, code_res = code_region("PROVENCE-ALPES-COTE D'AZUR")
print(f"Code région (IPS) : {code_ips}")
print(f"Code région (Résultats) : {code_res}")

verif_jointure()

# Affiche les valeurs manquantes par colonne.
print("Nombre de valeurs manquantes par colonne après le merge :")
print(verif())

# Ajout de stats manquantes après verifs de la matinée
stats_par_secteur()


# Taux de mentions moyen et écart entre les lycées privés et publics
l_privees()
l_publics()
ecart()
pub_priv()

# Tranches IPS
verif_tranches_ips()

# Nuage de points : IPS et taux de mentions, une couleur par secteur
ips_taux_secteur()
# Par tranche d'IPS : taux de mentions moyen de chaque secteur, avec l'effectif de chaque barre
mentions_par_tranche()
