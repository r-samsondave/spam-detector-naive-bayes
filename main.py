from src.data_loader import load_dataset
from src.data_split import split_data
from src.naive_bayes import *
from src.evaluation import *
from src.data_analysis import count_symbols, find_false_negatives

documents, labels = load_dataset()

# split the dataset into training and testing sets.
x_train, y_train, x_test, y_test = split_data(documents, labels)



# created a model
model = NaiveBayesClassifier()
# train model
model.fit(x_train, y_train)

# model prediction to x_test
y_prediction = []
for message in x_test:
 model_prediction = model.predict(message)
 y_prediction.append(model_prediction)

# evaluation testing
accuracy = calculate_accuracy(y_test, y_prediction)
tp, fn, tn, fp = calculate_confusion_matrix(y_test, y_prediction)
precision = calculate_precision(tp, fp)
recall = calculate_recall(tp, fn)
f1_score = calculate_f1(precision, recall)

print(accuracy)
print(precision)
print(recall)
print(f1_score)
