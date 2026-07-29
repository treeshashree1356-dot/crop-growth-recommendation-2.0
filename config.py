import os


class Config:

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

    DATASET_PATH = os.path.join(
        BASE_DIR,
        "dataset",
        "Crop_recommendation.csv"
    )

    MODEL_DIR = os.path.join(
        BASE_DIR,
        "saved_models"
    )

    MODEL_PATH = os.path.join(
        MODEL_DIR,
        "random_forest.pkl"
    )

    LABEL_ENCODER_PATH = os.path.join(
        MODEL_DIR,
        "label_encoder.pkl"
    )

    FEATURE_NAMES_PATH = os.path.join(
        MODEL_DIR,
        "feature_names.pkl"
    )

    SECRET_KEY = "CropRecommendation123"