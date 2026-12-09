import matplotlib.pyplot as plt
import pandas as pd

# Lire les deux fichiers avec pd.read_csv, code uai en texte, j'ai ajouté les codes région en texte.
# Lire le fichier IPS Lycées.
lycees_ips = pd.read_csv(
    "data/ips-lycees.csv", sep=";", dtype={"uai": str, "code_region_insee": str}
)
# Lire le fichier Résultats Lycées
lycees_resultats = pd.read_csv(
    "data/resultats-lycees.csv", sep=";", dtype={"uai": str, "code_region": str}
)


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
    ["uai", "code_region_insee", "region_academique", "ips_voie_gt"]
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


def compte():
    """
    Compte le nombre de lycées dans chaque fichier.
    """
    return len(lycees_ips), len(lycees_resultats), len(resultats)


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


def ips_taux_secteur():
    """
    Crée un nuage de points avec l'IPS et le taux de mentions, une couleur par secteur.
    """
    plt.figure(figsize=(10, 6))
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
    plt.title("Nuage de points : IPS et taux de mentions par secteur")
    plt.legend()
    plt.grid()
    plt.savefig("figures/nuage-ips-mentions.png")
    plt.show()
