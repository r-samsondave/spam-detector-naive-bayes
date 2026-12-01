from collections import Counter
from src.preprocessing import preprocessing


def build_vocabulary(documents, min_bigram_df=2):
    vocabulary = set()
    bigram_doc_freq = Counter()

    for document in documents:
        tokens = preprocessing(document)
        for token in tokens:
            if " " not in token:
                vocabulary.add(token)
        # Count each 2-word phrase at most once per message
        for token in set(tokens):
            if " " in token:
                bigram_doc_freq[token] += 1

    for bigram, df in bigram_doc_freq.items():
        if df >= min_bigram_df:
            vocabulary.add(bigram)

    return sorted(vocabulary)