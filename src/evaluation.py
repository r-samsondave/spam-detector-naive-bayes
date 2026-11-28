from tkinter.constants import ACTIVE


def calculate_accuracy(y_correct_labels, y_prediction):
    count = 0

    for actual_label, predicted_label in zip(y_correct_labels, y_prediction):
        if actual_label == predicted_label:
            count += 1

    result = count / len(y_correct_labels)

    return result