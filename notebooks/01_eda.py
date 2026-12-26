
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Loyiha papkasi
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Feature Engineering natijasini yuklash
data_path = os.path.join(
    BASE_DIR, "data", "app_usage_features.csv"
)
df = pd.read_csv(data_path)

# Bo'sh yorliqlarni alohida ko'rsatish
df["label"] = df["label"].fillna("").astype(str).str.strip()
df["label"] = df["label"].replace("", "Unlabeled")

# Grafiklarni saqlash papkasi
output_dir = os.path.join(BASE_DIR, "reports")
os.makedirs(output_dir, exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Dataset haqida ma'lumot
print("DATASET HAQIDA MA'LUMOT")
print(df.info())

print("\nSTATISTIK TAHLIL")
print(df[["usage_seconds", "session_hour"]].describe())

print("\nFAOLIYAT TURLARI")
print(df["label"].value_counts())

# 2. Faoliyat turlari taqsimoti
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="label", order=df["label"].value_counts().index)
plt.title("Activity Type Distribution")
plt.xlabel("Activity Type")
plt.ylabel("Number of Records")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "class_distribution.png"))
plt.show()

# 3. Dasturlardan foydalanish umumiy vaqti
app_usage = (
    df.groupby("app_name", as_index=False)["usage_seconds"]
    .sum()
    .sort_values("usage_seconds", ascending=False)
)

plt.figure(figsize=(10, 5))
sns.barplot(data=app_usage, x="app_name", y="usage_seconds")
plt.title("Total Application Usage Duration")
plt.xlabel("Application")
plt.ylabel("Usage (seconds)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "app_usage.png"))
plt.show()

# 4. Kategoriyalar bo'yicha foydalanish vaqti
category_usage = (
    df.groupby("app_category", as_index=False)["usage_seconds"]
    .sum()
    .sort_values("usage_seconds", ascending=False)
)

print("\nKATEGORIYALAR BO'YICHA FOYDALANISH VAQTI")
print(category_usage)

plt.figure(figsize=(10, 5))
sns.barplot(data=category_usage, x="app_category", y="usage_seconds")
plt.title("Usage Duration by Application Category")
plt.xlabel("Application Category")
plt.ylabel("Usage (seconds)")
plt.xticks(rotation=35)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "category_usage.png"))
plt.show()

print("\nEDA TAHLILI YAKUNLANDI!")
print("Grafiklar saqlandi:", output_dir)