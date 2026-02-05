import re

def detect_language(text: str) -> str:
    for ch in text:
        code = ord(ch)
        if 0x0C00 <= code <= 0x0C7F:
            return "te"
        if 0x0900 <= code <= 0x097F:
            return "sa"
    return "en"


def normalize_telugu(text: str) -> str:
    text = text.replace("।", ".")
    text = text.replace("॥", "... ")
    text = text.replace(",", ", ")
    return text


def normalize_sanskrit(text: str) -> str:
    text = text.replace("॥", "\n\n")
    text = text.replace("।", "\n")
    text = re.sub(r"([क-ह]{10,})", r"\1 ", text)  # break long compounds
    return text


def preprocess_text(text: str, lang: str) -> str:
    if lang == "te":
        return normalize_telugu(text)
    if lang == "sa":
        return normalize_sanskrit(text)
    return text
