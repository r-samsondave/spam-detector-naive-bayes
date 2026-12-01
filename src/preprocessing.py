import re  # For text processing


def preprocessing(document):
    # Capture whether the message has ALL CAPS words (3+ letters) before lowercasing
    caps_tokens = ["tok_caps"] if re.search(r"\b[A-Z]{3,}\b", document) else []

    text = document.lower()
    # Replace high-signal spam patterns with shared tokens before stripping symbols
    text = re.sub(r"(https?://\S+|www\.\S+|\b[a-z0-9-]+\.(?:com|co\.uk|net|org|uk)\S*)", " tok_url ", text)
    text = re.sub(r"[£$€]", " tok_currency ", text)
    text = re.sub(r"\b\d{5,}\b", " tok_phone ", text)

    cleaned_document = re.sub(r"[^a-zA-Z0-9_\s]", " ", text)
    tokenized_text = cleaned_document.split() + caps_tokens

    return tokenized_text