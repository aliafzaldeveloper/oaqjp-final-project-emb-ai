# Blank input handling in server.py:
text_to_analyze = request.args.get("textToAnalyze", "")
if not text_to_analyze.strip():
    return "Invalid text! Please try again!", 400
