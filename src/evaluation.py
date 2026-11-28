def calculate_accuracy(y_correct_labels, y_prediction):
    count = 0

    for actual_label, predicted_label in zip(y_correct_labels, y_prediction):
        if actual_label == predicted_label:
            count += 1

    result = count / len(y_correct_labels)

    return result


def calculate_confusion_matrix(y_correct_labels, y_prediction):

    tp = 0
    fn = 0
    tn = 0
    fp = 0

    for actual_label, predicted_label in zip(y_correct_labels, y_prediction):

        if actual_label == "spam" and predicted_label == "spam":
            tp += 1
        elif actual_label == "spam" and predicted_label == "not_spam":
            fn += 1
        elif actual_label == "not_spam" and predicted_label == "not_spam":
            tn += 1
        elif actual_label == "not_spam" and predicted_label == "spam":
            fp += 1


    return tp, fn, tn, fp

def calculate_precision(tp, fp):

    if tp + fp == 0:
        return 0.0

    precision = tp / (tp + fp)

    return precision

def calculate_recall(tp, fn):

    if tp + fn == 0:
        return 0.0

    recall = tp / (tp + fn)

    return recall


def calculate_f1(precision, recall):

    if precision + recall == 0:
        return 0.0

    f1_score = (precision * recall) / (precision + recall) * 2

    return f1_score