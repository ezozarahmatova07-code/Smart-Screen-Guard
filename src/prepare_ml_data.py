
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "app_usage_features.csv"
OUTPUT_PATH = BASE_DIR / "data" / "ml_dataset.csv"

df = pd.read_csv(INPUT_PATH)

# Bo'sh yorliqlarni chiqarib tashlash
df["label"] = df["label"].fillna("").astype(str).str.strip().str.lower()

df = df[df["label"] != ""]

# Faqat kerakli 4 ta sinfni qoldirish
valid_labels = [
    "productive",
    "neutral",
    "distracting",
    "gaming"
]

df = df[df["label"].isin(valid_labels)].copy()

# ML uchun target ustuni
df["target"] = df["label"]

# Kerakli ustunlar
df = df[
    [
        "app_name",
        "usage_seconds",
        "session_hour",
        "is_weekend",
        "app_category",
        "target"
    ]
]

df.to_csv(OUTPUT_PATH, index=False)

print("ML DATASET TAYYOR!")
print("Jami yozuvlar:", len(df))

print("\nFaoliyat turlari:")
print(df["target"].value_counts())

print("\nSaqlangan fayl:", OUTPUT_PATH)

# Ma'lumotlar yetarliligini tekshirish
print("\nML UCHUN TEKSHIRUV:")

if len(df) < 100:
    print("Ma'lumotlar hozircha kam. Yana kuzatuv va yorliqlash kerak.")
else:
    print("Umumiy yozuvlar soni yetarli bo'lishi mumkin.")

if not df.empty and df["target"].value_counts().min() < 20:
    print("Ayrim sinflarda yozuvlar kam. Sinflarni muvozanatlash kerak.")