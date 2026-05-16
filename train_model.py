from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "dataset.csv"
MODEL_PATH = BASE_DIR / "model" / "career_model.pkl"

TEXT_COLUMNS = [
    "skills_text",
    "soft_skills",
    "interests_text",
    "tools_text",
    "industries_text",
    "work_pref",
    "learning_style",
    "math_level",
    "env_pref",
]


def load_dataset():
    df = pd.read_csv(DATA_PATH)
    missing = [column for column in ["stream", "marks_10", "marks_12", "cgpa", "personality", "career_target"] if column not in df.columns]
    if missing:
        raise ValueError(f"dataset.csv is missing required columns: {missing}")

    for column in TEXT_COLUMNS:
        if column not in df.columns:
            df[column] = ""

    df["text_combined"] = df[TEXT_COLUMNS].fillna("").agg(" ".join, axis=1)
    return df


def build_pipeline():
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", Pipeline([("scaler", StandardScaler())]), ["marks_10", "marks_12", "cgpa"]),
            ("cat", OneHotEncoder(handle_unknown="ignore"), ["stream", "personality"]),
            ("txt", TfidfVectorizer(min_df=2, ngram_range=(1, 2), max_features=1800), "text_combined"),
        ]
    )

    return Pipeline(
        [
            ("preprocessor", preprocessor),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=450,
                    min_samples_leaf=2,
                    class_weight="balanced_subsample",
                    random_state=42,
                ),
            ),
        ]
    )


def main():
    df = load_dataset()
    x = df[["stream", "marks_10", "marks_12", "cgpa", "text_combined", "personality"]]
    y = df["career_target"]

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    model = build_pipeline()
    print("Training career recommendation model...")
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)

    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print(f"Model saved to: {MODEL_PATH}")
    print(f"Test accuracy: {accuracy * 100:.2f}%")
    print("\nClass report:")
    print(classification_report(y_test, predictions, zero_division=0))


if __name__ == "__main__":
    main()
