# analysis, check the prediction and its actual label
def misclassification_analysis(x_test, y_test, y_prediction):
    for message, label, pred in zip(x_test, y_test, y_prediction):
        if label != pred:
            return f"message: {message}, actual: {label}, pred: {pred} "


# check documents containing symbol
def count_symbols(documents):
    count = 0
    for document in documents:
        if "£" in document:
            count += 1
            print(document)
            if count == 5:
                break

    return count

# error analysis
def find_false_negatives(x_test, y_test, y_prediction):
    false_negative_messages = []
    for message, label, pred in zip(x_test, y_test, y_prediction):
        if label == "spam" and pred == "not_spam":
            false_negative_messages.append(message)

    return false_negative_messages