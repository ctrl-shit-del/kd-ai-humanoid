from typing import Dict
from textblob import TextBlob

class EmotionAnalyzer:
    def analyze_text(self, text: str) -> Dict:
        blob = TextBlob(text)
        polarity = float(blob.sentiment.polarity)
        label = (
            "positive" if polarity > 0.2 else
            "negative" if polarity < -0.2 else
            "neutral"
        )
        return {"label": label, "valence": polarity}
