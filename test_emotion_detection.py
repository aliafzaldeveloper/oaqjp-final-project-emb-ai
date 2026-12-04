"""Unit tests for the emotion detection package."""

import unittest
from unittest.mock import Mock, patch

from EmotionDetection.emotion_detection import (
    EMOTION_URL,
    emotion_detector,
)


class TestEmotionDetector(unittest.TestCase):
    """Test normal results and invalid input handling without network calls."""

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_returns_all_emotions_and_dominant_emotion(self, mock_post):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.01,
                    "disgust": 0.02,
                    "fear": 0.03,
                    "joy": 0.90,
                    "sadness": 0.04,
                }
            }]
        }
        mock_post.return_value = mock_response

        result = emotion_detector("I love this new technology.")

        self.assertEqual(
            set(result),
            {"anger", "disgust", "fear", "joy", "sadness", "dominant_emotion"},
        )
        self.assertEqual(result["dominant_emotion"], "joy")
        mock_post.assert_called_once()
        self.assertEqual(mock_post.call_args.args[0], EMOTION_URL)

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_http_400_returns_none(self, mock_post):
        mock_response = Mock()
        mock_response.status_code = 400
        mock_post.return_value = mock_response

        self.assertIsNone(emotion_detector("invalid request"))

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_blank_text_returns_none_without_request(self, mock_post):
        self.assertIsNone(emotion_detector("   "))
        mock_post.assert_not_called()

    def test_non_string_returns_none(self):
        self.assertIsNone(emotion_detector(None))


if __name__ == "__main__":
    unittest.main()
