from stats import code_region

# Identifie que le code région soit bien le même dans les deux fichiers
print("Code région (IPS) :", code_region("PROVENCE-ALPES-COTE D'AZUR")[0])
print("Code région (Résultats) :", code_region("PROVENCE-ALPES-COTE D'AZUR")[1])

# l_privees(resultats)
# l_publics(resultats)
# ecart(resultats)
