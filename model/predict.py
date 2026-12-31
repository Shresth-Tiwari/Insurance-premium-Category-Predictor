import pickle
import pandas as pd
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent / "model.pkl"

with MODEL_PATH.open("rb") as f:
    model=pickle.load(f)

Model_version='1.0.0'

class_labels=model.classes_.tolist()
def output(data:dict):
    input_frame = pd.DataFrame([data])
    pre = model.predict(input_frame)[0]
    probabilities = model.predict_proba(input_frame)[0]
    confidence = max(probabilities)

    class_probs = {
        str(label): round(float(probability), 4)
        for label, probability in zip(class_labels, probabilities)
    }

    return {
        "Predicted_category": str(pre),
        "confidence": round(float(confidence), 4),
        "class_probabilities": class_probs
    }

