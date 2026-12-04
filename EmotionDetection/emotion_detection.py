"""Call the IBM Skills Network Watson NLP emotion prediction service."""

import requests

EMOTION_URL = (
    "https://sn-watson-emotion.labs.skills.network/"
    "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
MODEL_ID = "emotion_aggregated-workflow_lang_en_stock"
EMOTION_KEYS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return five emotion scores and the dominant emotion.

    Returns None for blank input or an HTTP 400 response. Other HTTP or
    response-format errors are allowed to raise, so callers can diagnose them.
    """
    if not isinstance(text_to_analyze, str) or not text_to_analyze.strip():
        return None

    headers = {"grpc-metadata-mm-model-id": MODEL_ID}
    payload = {"raw_document": {"text": text_to_analyze}}

    response = requests.post(
        EMOTION_URL,
        json=payload,
        headers=headers,
        timeout=30,
    )

    if response.status_code == 400:
        return None

    response.raise_for_status()
    result = response.json()
    emotions = result["emotionPredictions"][0]["emotion"]

    scores = {key: float(emotions[key]) for key in EMOTION_KEYS}
    dominant_emotion = max(scores, key=scores.get)
    scores["dominant_emotion"] = dominant_emotion
    return scores
