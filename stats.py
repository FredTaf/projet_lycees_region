import pandas as pd

# Lire le fichier IPS Lycées
lycees_ips = pd.read_csv("data/ips-lycees.csv", sep=";")
# Lire le fichier Résultats Lycées
lycees_resultats = pd.read_csv("data/resultats-lycees.csv", sep=";")


def code_region(region_nom):
    """
    Filtre les résultats pour ne conserver que les établissements de la région.
    """
    resultats_region = lycees_resultats[
        lycees_resultats["libelle_region"] == region_nom
    ]
    ips_region = lycees_ips[lycees_ips["region_academique"] == region_nom]
    return (
        ips_region["code_region_insee"].iloc[0],
        resultats_region["code_region"].iloc[0],
    )

    # print(
    #     f"Taux de mentions moyen des lycées de la région {region_code} :{ips_region['taux_men_total'].mean():.1f}%"
    # )


def l_privees(resultats):
    """
    Filtre les résultats pour ne conserver que les établissements privés.
    """
    lycees_privees = resultats[resultats["secteur"] == "privé sous contrat"]
    print(
        f"Taux de mentions moyen des lycées privés sous contrat :{lycees_privees['taux_men_total'].mean():.1f}%"
    )


def l_publics(resultats):
    """
    Filtre les résultats pour ne conserver que les établissements privés.
    """
    lycees_publics = resultats[resultats["secteur"] == "public"]
    print(
        f"Taux de mentions moyen des lycées publics :{lycees_publics['taux_men_total'].mean():.1f}%"
    )


def ecart(resultats):
    """
    Calcule l'écart entre le taux de mentions moyen des lycées privés et publics.
    """
    lycees_privees = resultats[resultats["secteur"] == "privé sous contrat"]
    lycees_publics = resultats[resultats["secteur"] == "public"]

    taux_privees = lycees_privees["taux_men_total"].mean()
    taux_publics = lycees_publics["taux_men_total"].mean()

    ecart = taux_privees - taux_publics
    print(
        f"Écart entre le taux de mentions moyen des lycées privés et publics : {ecart:.1f} %"
    )
