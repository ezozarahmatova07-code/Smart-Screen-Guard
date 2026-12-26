
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "app_usage_clean.csv"
OUTPUT_PATH = BASE_DIR / "data" / "app_usage_features.csv"

df = pd.read_csv(INPUT_PATH)

# Dastur nomlarini standartlashtirish
df["app_name"] = (
    df["app_name"]
    .fillna("unknown")
    .astype(str)
    .str.strip()
    .str.lower()
)

# Dastur kategoriyalari
APP_CATEGORIES = {
    "vscode": "development",
    "code.exe": "development",
    "chrome": "browser",
    "edge": "browser",
    "msedge.exe": "browser",
    "word": "office",
    "excel": "office",
    "instagram": "social_media",
    "telegram": "communication",
    "youtube": "entertainment",
    "games": "gaming",
    "roblox": "gaming",
    "minecraft": "gaming",
    "fortnite": "gaming",
    "gta5": "gaming",
    "valorant": "gaming",
    "snippingtool.exe": "utility",
    "explorer.exe": "system"
}

df["app_category"] = (
    df["app_name"]
    .map(APP_CATEGORIES)
    .fillna("other")
)

# Yorliqlarni standartlashtirish
df["label"] = (
    df["label"]
    .fillna("")
    .astype(str)
    .str.strip()
    .str.lower()
)

# Natijani saqlash
df.to_csv(OUTPUT_PATH, index=False)

print("=" * 40)
print("FEATURE ENGINEERING YAKUNLANDI")
print("=" * 40)

print("Jami yozuvlar:", len(df))

print("\nDastur kategoriyalari:")
print(df["app_category"].value_counts())

print("\nFaoliyat yorliqlari:")
print(df["label"].value_counts())

print("\nBelgilanmagan yozuvlar:", (df["label"] == "").sum())

print("\nYakuniy ustunlar:")
print(df.columns.tolist())

print("\nFayl saqlandi:", OUTPUT_PATH)