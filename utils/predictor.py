import joblib
import os
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "saved_models",
    "random_forest.pkl"
)

ENCODER_PATH = os.path.join(
    BASE_DIR,
    "saved_models",
    "label_encoder.pkl"
)

FEATURE_PATH = os.path.join(
    BASE_DIR,
    "saved_models",
    "feature_names.pkl"
)

model = joblib.load(MODEL_PATH)
encoder = joblib.load(ENCODER_PATH)
feature_names = joblib.load(FEATURE_PATH)


def predict_crop(n, p, k, temperature, humidity, ph, rainfall):

    sample = np.array([[
        float(n),
        float(p),
        float(k),
        float(temperature),
        float(humidity),
        float(ph),
        float(rainfall)
    ]])

    probabilities = model.predict_proba(sample)[0]

    top_indexes = np.argsort(probabilities)[::-1][:4]

    recommendations = []

    for index in top_indexes:

        crop = encoder.inverse_transform([index])[0]

        confidence = round(probabilities[index] * 100, 2)

        recommendations.append({
            "crop": crop,
            "confidence": confidence
        })

    return recommendations