# Final project

AI-Based Emotion Detection Web Application using IBM Watson NLP and Flask.

## Features
- Detects anger, disgust, fear, joy, and sadness.
- Returns emotion scores and the dominant emotion.
- Provides a Flask web interface.
- Handles invalid/blank input and HTTP 400 responses.
- Includes unit tests.

## Setup
```bash
python3 -m pip install -r requirements.txt
```

## Run
```bash
python3 server.py
```
Open http://127.0.0.1:5000

## Test
```bash
python3 -m unittest -v
```

## Static analysis
```bash
python3 -m pip install pylint
pylint server.py
```

The Watson NLP service URL used by this course lab is hosted by IBM Skills Network. It may only be reachable from the course lab environment.
