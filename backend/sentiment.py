from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
import torch.nn.functional as F

MODEL_NAME = "j-hartmann/emotion-english-distilroberta-base"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)

EMOTION_LABELS = [
    "anger",
    "disgust",
    "fear",
    "joy",
    "neutral",
    "sadness",
    "surprise"
]

def analyze_sentiment(text: str) -> dict:
    """
    Runs sentiment analysis on the input text.
    Returns a dictionary:
    {
        "emotion": "joy",
        "confidence": 0.87
    }
    """

    inputs = tokenizer(text, return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs)

    probs = F.softmax(outputs.logits, dim=1)

    confidence, label_index = torch.max(probs, dim=1)
    emotion = EMOTION_LABELS[label_index.item()]
    confidence = confidence.item()

    return {
        "emotion": emotion,
        "confidence": confidence
    }

if __name__ == "__main__":
    print(analyze_sentiment("I feel really stressed today"))
