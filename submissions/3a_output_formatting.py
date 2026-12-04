import requests

def emotion_detector(text_to_analyze):
    url = ("https://sn-watson-emotion.labs.skills.network/"
           "v1/watson.runtime.nlp.v1/NlpService/EmotionPredict")
    headers = {"grpc-metadata-mm-model-id":
               "emotion_aggregated-workflow_lang_en_stock"}
    response = requests.post(
        url,
        json={"raw_document": {"text": text_to_analyze}},
        headers=headers
    )
    if response.status_code == 400:
        return None
    response.raise_for_status()
    emotions = response.json()["emotionPredictions"][0]["emotion"]
    scores = {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
    }
    scores["dominant_emotion"] = max(scores, key=scores.get)
    return scores
