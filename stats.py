import matplotlib.pyplot as plt
import pandas as pd

################################################################################
# Lire les deux fichiers avec pd.read_csv, code uai en texte, j'ai ajouté les codes région en texte.
# Lire le fichier IPS Lycées.
lycees_ips = pd.read_csv(
    "data/ips-lycees.csv", sep=";", dtype={"uai": str, "code_region_insee": str}
)
# Lire le fichier Résultats Lycées
lycees_resultats = pd.read_csv(
    "data/resultats-lycees.csv", sep=";", dtype={"uai": str, "code_region": str}
)


################################################################################
# Fonction de vérification que le code région soit bien le même dans les deux fichiers
def code_region(region_nom):
    """
    Filtre les résultats pour ne conserver que le code de la région.
    """
    ips_region = lycees_ips[lycees_ips["region_academique"] == region_nom]
    resultats_region = lycees_resultats[
        lycees_resultats["libelle_region"] == region_nom
    ]
    return (
        ips_region["code_region_insee"].iloc[0],
        resultats_region["code_region"].iloc[0],
    )


################################################################################
# Récupération des codes région pour PACA
code_reg_ips, code_reg_res = code_region("PROVENCE-ALPES-COTE D'AZUR")
################################################################################
# 3. Filtrage sur la région PACA, l'année et sélection des colonnes utiles (avant jointure)
paca_resultats = lycees_resultats[
    (lycees_resultats["code_region"] == code_reg_res)
    & (lycees_resultats["annee"] == 2025)
][
    [
        "uai",
        "code_region",
        "libelle_region",
        "secteur",
        "taux_men_total",
        "va_men_total",
    ]
].copy()


################################################################################
def verif_jointure():
    """
    Affiche le nombre de lycées PACA avant/après la jointure
    et les valeurs manquantes sur les colonnes analysées.
    """
    print("Lycées avant la jointure :", len(paca_resultats))
    print("Lycées après la jointure :", len(resultats))
    print("Valeurs manquantes :")
    print(resultats[["taux_men_total", "va_men_total", "ips_voie_gt"]].isna().sum())
    print("-" * 40)


# Garder la région choisie et l'année : session 2025, rentrée 2024-2025
lycees_resultats = lycees_resultats[
    (lycees_resultats["code_region"] == code_region("PROVENCE-ALPES-COTE D'AZUR")[1])
    & (lycees_resultats["annee"] == 2025)
]

lycees_ips = lycees_ips[
    (lycees_ips["code_region_insee"] == code_region("PROVENCE-ALPES-COTE D'AZUR")[0])
    & (lycees_ips["rentree_scolaire"] == "2024-2025")
].copy()

# Garder les colonnes utiles
lycees_ips = lycees_ips[
    ["uai", "code_region_insee", "region_academique", "ips_voie_gt", "ips_etab"]
]
lycees_resultats = lycees_resultats[
    [
        "uai",
        "code_region",
        "libelle_region",
        "secteur",
        "taux_men_total",
        "va_men_total",
    ]
]

# Fusion des deux tables sur le code UAI
resultats = pd.merge(lycees_resultats, lycees_ips, on="uai", how="inner")


def verif():
    """
    Compte les valeurs manquantes par colonne.
    """
    return resultats.isna().sum()
    # return nb_ips, nb_res, nb_merge


def l_privees():
    """
    Filtre les résultats pour ne conserver que les établissements privés.
    """
    lycees_privees = resultats[resultats["secteur"] == "privé sous contrat"]
    print(
        f"Taux de mentions moyen des lycées privés sous contrat :{lycees_privees['taux_men_total'].mean():.1f} %"
    )
    print(
        f"IPS moyen des lycées privés sous contrat :{lycees_privees['ips_voie_gt'].mean():.1f}"
    )


def l_publics():
    """
    Filtre les résultats pour ne conserver que les établissements privés.
    """
    lycees_publics = resultats[resultats["secteur"] == "public"]
    print(
        f"Taux de mentions moyen des lycées publics :{lycees_publics['taux_men_total'].mean():.1f} %"
    )
    print(f"IPS moyen des lycées publics :{lycees_publics['ips_voie_gt'].mean():.1f}")


def pub_priv():
    print(resultats.groupby("secteur")[["ips_voie_gt", "ips_etab"]].mean().round(1))


def ecart():
    """
    Calcule l'écart entre le taux de mentions moyen des lycées privés et publics.
    """
    lycees_privees = resultats[resultats["secteur"] == "privé sous contrat"]
    lycees_publics = resultats[resultats["secteur"] == "public"]

    taux_privees = lycees_privees["taux_men_total"].mean()
    taux_publics = lycees_publics["taux_men_total"].mean()

    ips_privees = lycees_privees["ips_voie_gt"].mean()
    ips_publics = lycees_publics["ips_voie_gt"].mean()

    ecart_men = taux_privees - taux_publics
    ecart_ips = ips_privees - ips_publics
    print(
        f"Écart entre le taux de mentions moyen des lycées privés et publics : {ecart_men:.1f} %"
    )
    print(f"Écart entre l'IPS moyen des lycées privés et publics : {ecart_ips:.1f}")


def stats_par_secteur():
    """
    Affiche l'effectif, le taux de mentions moyen, l'IPS moyen
    et la valeur ajoutée moyenne par secteur.
    """
    for secteur in ["public", "privé sous contrat"]:
        groupe = resultats[resultats["secteur"] == secteur]
        effectif = len(groupe)
        taux_men = groupe["taux_men_total"].mean()
        ips_moy = groupe["ips_voie_gt"].mean()
        va_moy = groupe["va_men_total"].mean()

        print(f"--- Secteur : {secteur} ---")
        print(f"Effectif : {effectif} lycées")
        print(f"Taux de mentions moyen : {taux_men:.1f} %")
        print(f"IPS moyen : {ips_moy:.1f}")
        print(f"Valeur ajoutée moyenne : {va_moy:.1f}\n")
    # Calcul de la corrélation entre l'IPS et le taux de mentions avec la méthode corr() de pandas cf doc : https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.corr.html
    print(
        f"Corrélation IPS / Mentions : {resultats['ips_voie_gt'].corr(resultats['taux_men_total']):.2f}"
    )


def verif_tranches_ips():
    """
    Répartit les lycées par tranches d'IPS et par secteur,
    et vérifie que le total correspond bien au nombre de lycées.
    """
    bornes = [0, 110, 125, 140, 200]
    noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]

    # Création de la colonne tranche sur ton tableau PACA fusionné
    resultats["tranche"] = pd.cut(resultats["ips_voie_gt"], bins=bornes, labels=noms)

    effectifs = resultats.pivot_table(
        index="tranche",
        columns="secteur",
        values="uai",
        aggfunc="count",
        observed=False,
    )
    print(effectifs)
    print("Total :", effectifs.sum().sum(), "lycées sur", len(resultats))
    print("-" * 40)


def ips_taux_secteur():
    """
    Nuage de points avec l'IPS et le taux de mentions, avec couleur par secteur.
    """
    plt.scatter(
        resultats[resultats["secteur"] == "public"]["ips_voie_gt"],
        resultats[resultats["secteur"] == "public"]["taux_men_total"],
        color="blue",
        label="Public",
    )
    plt.scatter(
        resultats[resultats["secteur"] == "privé sous contrat"]["ips_voie_gt"],
        resultats[resultats["secteur"] == "privé sous contrat"]["taux_men_total"],
        color="red",
        label="Privé sous contrat",
    )
    plt.xlabel("IPS")
    plt.ylabel("Taux de mentions")
    plt.title("IPS et taux de mentions par secteur")
    plt.legend()
    plt.grid()
    plt.savefig("figures/nuage-ips-mentions.png")
    plt.show()


def mentions_par_tranche():
    """
    Taux de mentions moyen par tranche d'IPS et par secteur,
    plus l'effectif de chaque barre.
    """
    # creation d'un df en copie avec nettoyage des lignes sans IPS ou sans taux de mentions
    resultats_nettoyes = resultats.dropna(
        subset=["ips_voie_gt", "taux_men_total"]
    ).copy()

    # creation des tranches d'IPS à voir si il faut ajuster les bornes
    bornes = [60, 95, 115, 130, 170]
    etiquettes = ["< 95", "95 - 115", "115 - 130", "130 et +"]
    resultats_nettoyes["tranche_ips"] = pd.cut(
        resultats_nettoyes["ips_voie_gt"], bins=bornes, labels=etiquettes, right=False
    )

    # Calcul de la moyenne et de l'effectif par tranche et par secteur
    stats = (
        resultats_nettoyes.groupby(["tranche_ips", "secteur"], observed=False)[
            "taux_men_total"
        ]
        .agg(moyenne="mean", effectif="count")
        .unstack()
    )

    # On garde l'ordre Public (bleu) puis Privé (rouge) comme dans votre nuage de points
    secteurs = ["public", "privé sous contrat"]
    ax = stats["moyenne"][secteurs].plot(
        kind="bar",
        color=["blue", "red"],
    )

    # Affiche le taux de mentions moyen au-dessus de chaque barre
    # for conteneur, secteur in zip(ax.containers, secteurs):
    #     ax.bar_label(conteneur, fmt="%.1f")
    # Ajout de l'effectif (n=...) au-dessus de chaque barre
    for conteneur, secteur in zip(ax.containers, secteurs):
        effectifs = [f"n={val}" for val in stats["effectif"][secteur]]
        ax.bar_label(conteneur, labels=effectifs, padding=3)
    plt.xlabel("Tranche d'IPS")
    plt.ylabel("Taux de mentions moyen (%)")
    plt.title("Taux de mentions moyen par tranche d'IPS et par secteur")
    plt.legend(["Public", "Privé sous contrat"])
    plt.xticks(rotation=0)  # Améliore l'affichage des étiquettes sur l'axe des x
    plt.savefig("figures/barres-tranches-ips-mentions.png")
    plt.show()
    ###########################################################################################################


# Code Selim-----------------------------------------------------------------------------------------------
# resultats = pd.read_csv("data/resultats-lycees.csv", dtype={"uai": str})
# ips = pd.read_csv("data/ips-lycees-rhone.csv", dtype={"uai": str})

# # Une ligne par lycée : résultats et IPS
# lycees = resultats.merge(ips[["uai", "ips_voie_gt"]], on="uai")

# # Une couleur par secteur, la même dans les deux graphes
# couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}

# # 1. Nuage de points : une couleur par secteur
# for secteur in ["public", "privé sous contrat"]:
#     groupe = lycees[lycees["secteur"] == secteur]
#     plt.scatter(
#         groupe["ips_voie_gt"],
#         groupe["taux_men_total"],
#         label=secteur,
#         color=couleurs[secteur],
#     )

# plt.xlabel("IPS de la voie générale et technologique")
# plt.ylabel("Taux de mentions, en %")
# plt.title("IPS et taux de mentions des lycées")
# plt.legend()
# plt.savefig("figures/nuage-ips-mentions.png")
# plt.show()
###########################################################################################################
###########################################################################################################
# Code Selim-----------------------------------------------------------------------------------------------
# # 2. Taux de mentions moyen par tranche d'IPS et par secteur
# bornes = [0, 110, 125, 140, 200]
# noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
# lycees["tranche"] = pd.cut(lycees["ips_voie_gt"], bins=bornes, labels=noms)

# moyennes = lycees.groupby(["tranche", "secteur"], observed=False)["taux_men_total"].mean()
# tableau = moyennes.unstack()
# print(tableau.round(1))
# print(lycees.groupby(["tranche", "secteur"], observed=False).size().unstack())

# tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])
# plt.xlabel("Tranche d'IPS")
# plt.ylabel("Taux de mentions moyen, en %")
# plt.title("Taux de mentions moyen par tranche d'IPS")
# plt.xticks(rotation=0)
# plt.savefig("figures/tranches-ips.png")
# plt.show()
