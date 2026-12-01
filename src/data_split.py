import random # for data shuffling



def split_data(documents, labels):
    """Deduplicate messages and perform a stratified 80/20 train/test split."""
    x_train = []
    y_train = []
    x_test = []
    y_test = []

    # Remove exact duplicate messages before splitting to prevent train/test leakage
    seen = set()
    spam_items = []
    not_spam_items = []
    for document, label in zip(documents, labels):
        if document in seen:
            continue
        seen.add(document)
        if label == "spam":
            spam_items.append((document, label))
        else:
            not_spam_items.append((document, label))

    rng = random.Random(42)  # 42 is just a seed
    rng.shuffle(spam_items)
    rng.shuffle(not_spam_items)

    # Stratified 80/20 split so train and test keep the same spam ratio
    spam_train_size = int(len(spam_items) * 0.8)
    not_spam_train_size = int(len(not_spam_items) * 0.8)

    training_set = spam_items[:spam_train_size] + not_spam_items[:not_spam_train_size]
    testing_set = spam_items[spam_train_size:] + not_spam_items[not_spam_train_size:]

    rng.shuffle(training_set)
    rng.shuffle(testing_set)

    for document, label in training_set:
        x_train.append(document)
        y_train.append(label)

    for document, label in testing_set:
        x_test.append(document)
        y_test.append(label)

    return x_train, y_train, x_test, y_test



