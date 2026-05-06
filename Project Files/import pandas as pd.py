import pandas as pd

df = pd.read_csv("../Datasets/phishing_legit_dataset_KD_10000.csv")

print("--- DataFrame Columns ---")
print(df.columns)

print("\n--- First 3 Rows ---")
print(df.head(3))

print("\n--- Class Distribution of 'label' ---")
print(df['label'].value_counts())


text_cols = ["subject", "body", "keywords"]  # adjust to real names

df["text"] = df[text_cols].fillna("").agg(" ".join, axis=1)
df = df.dropna(subset=["text"])


from sklearn.model_selection import train_test_split

X = df["text"].values
y = df["label"].values    # or whatever the label column is

X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp
)
