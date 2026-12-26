
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "data" / "app_usage.csv"
OUTPUT_PATH = BASE_DIR / "data" / "app_usage_clean.csv"

df = pd.read_csv(INPUT_PATH)

# Ustunlarni tekshirish
required_columns = [
    "app_name",
    "usage_seconds",
    "session_hour",
    "is_weekend",
    "label"
]

if not all(column in df.columns for column in required_columns):
    raise ValueError("CSV faylda kerakli ustunlar mavjud emas!")

# Matnlarni tozalash
df["app_name"] = df["app_name"].astype(str).str.strip().str.lower()
df["label"] = df["label"].fillna("").astype(str).str.strip().str.lower()

# Raqamli ustunlarni tekshirish
for column in ["usage_seconds", "session_hour", "is_weekend"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Windows tizim jarayonlarini chiqarish
system_processes = [
    "explorer.exe",
    "searchhost.exe",
    "applicationframehost.exe",
    "lockapp.exe"
]

df = df[~df["app_name"].isin(system_processes)].copy()

# Noto'g'ri yozuvlarni chiqarish
df = df.dropna(subset=[
    "app_name",
    "usage_seconds",
    "session_hour",
    "is_weekend"
])

df = df[
    (df["usage_seconds"] >= 1) &
    (df["session_hour"].between(0, 23)) &
    (df["is_weekend"].isin([0, 1]))
]

# Natijani saqlash
df.to_csv(OUTPUT_PATH, index=False)

print("TOZALASH YAKUNLANDI")
print("Jami yozuvlar:", len(df))
print("\nDasturlar:")
print(df["app_name"].value_counts())
print("\nFaoliyat yorliqlari:")
print(df["label"].value_counts())
print("\nFayl saqlandi:", OUTPUT_PATH)
# Yorlig'i bo'sh bo'lgan dasturlarni ko'rish
empty_labels = df[df["label"].isna() | (df["label"] == "")]

print("\nYorlig'i bo'sh yozuvlar:")
print(empty_labels[["app_name", "usage_seconds"]].to_string(index=False))
# ML uchun yorlig'i mavjud yozuvlarni ajratish
df_ml = df[df["label"].isin([
    "productive",
    "neutral",
    "distracting",
    "gaming"
])].copy()

# ML uchun tayyor faylni saqlash
ml_path = BASE_DIR / "data" / "ml_dataset.csv"
df_ml.to_csv(ml_path, index=False)

print("\nML UCHUN TAYYOR MA'LUMOTLAR")
print("Jami yozuvlar:", len(df_ml))
print("\nSinflar:")
print(df_ml["label"].value_counts())
print("\nFayl saqlandi:", ml_path)