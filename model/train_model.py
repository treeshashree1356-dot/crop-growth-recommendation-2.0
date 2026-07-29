import os
import sys
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

# Add parent directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config import Config

# -------------------------------------
# Create saved_models folder
# -------------------------------------
os.makedirs(Config.MODEL_DIR, exist_ok=True)

# -------------------------------------
# Load Dataset
# -------------------------------------
print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_csv(Config.DATASET_PATH)

print(df.head())

print("\nDataset Shape :", df.shape)

print("\nColumns :")

print(df.columns)

# -------------------------------------
# Features and Target
# -------------------------------------

X = df.drop("label", axis=1)

y = df["label"]

# -------------------------------------
# Encode Labels
# -------------------------------------

encoder = LabelEncoder()

y = encoder.fit_transform(y)

# -------------------------------------
# Train Test Split
# -------------------------------------

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)

# -------------------------------------
# Train Model
# -------------------------------------

print("\nTraining Random Forest Model...")

model = RandomForestClassifier(

    n_estimators=200,

    random_state=42

)

model.fit(X_train, y_train)

# -------------------------------------
# Test Model
# -------------------------------------

prediction = model.predict(X_test)

accuracy = accuracy_score(

    y_test,

    prediction

)

print("\nAccuracy : {:.2f}%".format(accuracy * 100))

print("\nClassification Report\n")

print(

    classification_report(

        y_test,

        prediction,

        target_names=encoder.classes_

    )

)

# -------------------------------------
# Save Model
# -------------------------------------

joblib.dump(

    model,

    Config.MODEL_PATH

)

joblib.dump(

    encoder,

    Config.LABEL_ENCODER_PATH

)

joblib.dump(

    list(X.columns),

    Config.FEATURE_NAMES_PATH

)

print("\n" + "=" * 60)

print("MODEL SAVED SUCCESSFULLY")

print("=" * 60)

print("\nSaved Files")

print("--------------------------")

print(Config.MODEL_PATH)

print(Config.LABEL_ENCODER_PATH)

print(Config.FEATURE_NAMES_PATH)