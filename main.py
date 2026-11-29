from src.data_loader import load_dataset
from src.data_split import split_data
from src.naive_bayes import *
from src.evaluation import *

documents, labels = load_dataset()

# split the dataset into training and testing sets.
x_train, y_train, x_test, y_test = split_data(documents, labels)

# vocabulary using training data
vocabulary = build_vocabulary(x_train)
vocabulary_size = len(vocabulary)

# Identifier of count_words
(spam_word_counts,
 total_spam_count,
 not_spam_word_counts,
 total_not_spam_count) = count_words_by_class(x_train, y_train)

# class_prior for spam and not_spam
prior_spam = calculate_class_prior("spam", y_train)
prior_not_spam = calculate_class_prior("not_spam", y_train)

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



# analysis
def misclassification_analysis(x_test, y_test, y_prediction):
 for message, label, pred in zip(x_test, y_test, y_prediction):
  if label != pred:
   return f"message: {message}, actual: {label}, pred: {pred} "


# check documents containing Â
def count_symbol(x_train):
 count = 0
 for document in x_train:
   if "Â" in document:
    count += 1

 return count

print(find_symbol(x_train))