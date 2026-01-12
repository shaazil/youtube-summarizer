import re

def clean_transcript(text):
    """
    Minimal cleaning for YouTube transcripts.
    """

    text = re.sub(r"\[.*?\]", "", text)
    text = re.sub(r"\s+", " ", text)
    text=text.lower()
    return text.strip()