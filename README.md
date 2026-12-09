# Projet IPS
Dans la région `PROVENCE-ALPES-COTE D'AZUR`, les lycées privés font-ils mieux que les lycées publics ?

## Les données
Les données se trouvent dans le dossier `data/`, où **une ligne correspond à un établissement scolaire** :
* `data/ips-lycees.csv` : données IPS des lycées de France (colonne `ips`).
* `data/resultats-lycees.csv` : données résultats du BAC des lycées de France.
Dans les fichiers la régions porte le même nom, le code de la région est bien `93`.
Dans IPS il faut utiliser `code_region_insee`avec le code `93`pour sortir la bonne data.
Dans Résultats il faut utiliser `code_region` avec le code `93`pour sortir la bonne data.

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
Vous devez obtenir la création du fichier `xxx` et la sortie ci-dessous
```text

```

## Résultats
