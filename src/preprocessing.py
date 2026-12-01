import re  # For text processing


def preprocessing(document, include_bigrams=True):
    # Capture whether the message has ALL CAPS words (3+ letters) before lowercasing
    caps_tokens = ["tok_caps"] if re.search(r"\b[A-Z]{3,}\b", document) else []

    text = document.lower()
    # Replace high-signal spam patterns with shared tokens before stripping symbols
    text = re.sub(r"(https?://\S+|www\.\S+|\b[a-z0-9-]+\.(?:com|co\.uk|net|org|uk)\S*)", " tok_url ", text)
    text = re.sub(r"[£$€]", " tok_currency ", text)
    text = re.sub(r"\b\d{5,}\b", " tok_phone ", text)

    cleaned_document = re.sub(r"[^a-zA-Z0-9_\s]", " ", text)
    words = cleaned_document.split()

    if include_bigrams and len(words) >= 2:
        bigrams = [f"{words[i]} {words[i + 1]}" for i in range(len(words) - 1)]
        return words + bigrams + caps_tokens

    return words + caps_tokens