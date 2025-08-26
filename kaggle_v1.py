import pandas as pd

# Charger
df = pd.read_csv("Train.csv")  # ou pd.read_excel("fichier.xlsx")

# Garder la colonne texte
df_text = df[["transcription"]].dropna()

# Nettoyer : enlever doublons, lignes vides ou trop courtes
df_text = df_text.drop_duplicates()
df_text = df_text[df_text["transcription"].str.strip().str.len() > 2]

# Corriger encodage
df_text["transcription"] = (
    df_text["transcription"]
    .str.encode("utf-8", "ignore")
    .str.decode("utf-8")
)

# Sauvegarder un corpus propre
df_text.to_csv("wolof_clean.csv", index=False, encoding="utf-8")
print("✅ Corpus wolof_clean.csv prêt !")
