

import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "news_classifier.pkl"


def predict_category(article_text):

    model = joblib.load(MODEL_PATH)

    probabilities = model.predict_proba([article_text])[0]

    results = sorted(
        zip(model.classes_, probabilities),
        key=lambda x: x[1],
        reverse=True
    )

    predicted_category = results[0][0]

    return predicted_category, results


if __name__ == "__main__":

    text = """
    Scientists develop a new artificial intelligence
    system to help doctors detect diseases using medical images.
    """

    category, results = predict_category(text)

    print("\nPREDICTED CATEGORY:", category)

    print("\nCATEGORY PROBABILITIES:")

    for label, probability in results:

        print(f"{label}: {probability * 100:.2f}%")
