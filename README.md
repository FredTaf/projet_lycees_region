# Projet IPS (Brief 6 bis)
Dans la région `PROVENCE-ALPES-COTE D'AZUR`, les lycées privés font-ils mieux que les lycées publics ?

## Les données
Les données se trouvent dans le dossier `data/`, où **une ligne correspond à un établissement scolaire** :
* `data/ips-lycees.csv` : données IPS des lycées de France (colonne `ips`).
* `data/resultats-lycees.csv` : données résultats du BAC des lycées de France.
Dans les fichiers la régions porte le même nom, le code de la région est bien `93`.
Dans IPS il faut utiliser `code_region_insee`avec le code `93`pour sortir la bonne data.
Dans Résultats il faut utiliser `code_region` avec le code `93`pour sortir la bonne data.
* `figures/nuage-ips-mentions.png` : sauve le graphe IPS / mentions / secteurs.

### Extraction et Nettoyage
Lire les deux fichiers avec pd.read_csv, code uai en texte
Garder la région choisie et l'année : session 2025, rentrée 2024-2025
Garder les colonnes utiles : uai, secteur, taux_men_total, va_men_total, ips_voie_gt
Compter les valeurs manquantes de chaque colonne
Joindre les deux fichiers par le code UAI ; compter les lycées avant et après la jointure

## Installer
Ouvrez un terminal dans le dossier du projet (`projet_lycees_region`), créez l'environnement virtuel et installez `pandas` avec `uv` (contenu dans requirements.txt):

```bash
uv venv                                                                                
uv pip install -r requirements.txt
uv run python main.py
```
## Lancer
Exécutez le script depuis la racine du projet :
```bash
uv run main.py
```
Vous devez obtenir la création des fichiers 
* `figures/nuage-ips-mentions.png`
* `figures/barres-tranches-ips-mentions.png`

## Résultats
Code région (IPS) : 93
Code région (Résultats) : 93
Lycées avant la jointure : 172
Lycées après la jointure : 170
Valeurs manquantes :
taux_men_total     0
va_men_total      13
ips_voie_gt        0
dtype: int64
----------------------------------------
Nombre de valeurs manquantes par colonne après le merge :
uai                   0
code_region           0
libelle_region        0
secteur               0
taux_men_total        0
va_men_total         13
code_region_insee     0
region_academique     0
ips_voie_gt           0
ips_etab              0
dtype: int64
--- Secteur : public ---
Effectif : 102 lycées
Taux de mentions moyen : 59.5 %
IPS moyen : 110.4
Valeur ajoutée moyenne : 3.2

--- Secteur : privé sous contrat ---
Effectif : 68 lycées
Taux de mentions moyen : 75.0 %
IPS moyen : 128.0
Valeur ajoutée moyenne : 6.5

Corrélation IPS / Mentions : 0.81
Taux de mentions moyen des lycées privés sous contrat :75.0 %
IPS moyen des lycées privés sous contrat :128.0
Taux de mentions moyen des lycées publics :59.5 %
IPS moyen des lycées publics :110.4
Écart entre le taux de mentions moyen des lycées privés et publics : 15.5 %
Écart entre l'IPS moyen des lycées privés et publics : 17.7

### IPS moyen par secteur

| Secteur | IPS voie GT (`ips_voie_gt`) | IPS établissement (`ips_etab`) |
| :--- | :---: | :---: |
| **Privé sous contrat** | 128.0 | 126.0 |
| **Public** | 110.4 | 108.1 |

### Répartition des effectifs par tranche d'IPS

| Tranche d'IPS | Privé sous contrat | Public |
| :--- | :---: | :---: |
| **Moins de 110** | 6 | 48 |
| **110 à 125** | 18 | 44 |
| **125 à 140** | 31 | 9 |
| **Plus de 140** | 13 | 1 |

**Total :** 170 lycées sur 170

Par secteur : nombre de lycées, taux de mentions moyen, IPS moyen, valeur ajoutée moyenne
Corrélation entre l'IPS et le taux de mentions

### Relation entre IPS et taux de mentions par secteur
![Nuage de points IPS et taux de mentions](figures/nuage-ips-mentions.png)
* `figures/nuage-ips-mentions.png` : sauve le graphe IPS / mentions / secteurs.

### Taux de mentions moyen par tranche d'IPS
![Taux de mentions par tranche d'IPS](figures/barres-tranches-ips-mentions.png)
* `figures/barres-tranches-ips-mentions.png` : sauve le graphe IPS / mentions / secteurs.

## Conclusions :
En région PACA à la session 2025 (rentrée 2024-2025), les 170 lycées généraux et technologiques affichent un taux de mentions moyen de 75,0 % dans le privé (IPS moyen de 128,0 ; valeur ajoutée moyenne de +6,5 points) contre 59,5 % dans le public (IPS moyen de 110,4 ; valeur ajoutée moyenne de +3,2 points), soit un écart de 15,5 points de pourcentage (corrélation IPS/mentions de 0,81) qui se réduit nettement à tranche d'IPS comparable.