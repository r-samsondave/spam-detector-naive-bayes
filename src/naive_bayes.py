from src.preprocessing import preprocessing
import math

from src.vocabulary import build_vocabulary


def count_words_by_class(x_train, y_train, vocabulary=None):

    # dictionary for spam and not_spam
    spam_word_counts = {}
    not_spam_word_counts = {}

    # total words in each class
    total_spam_words = 0
    total_not_spam_words = 0

    for document, label in zip(x_train, y_train):
        tokens = preprocessing(document)
        if vocabulary is not None:
            tokens = [word for word in tokens if word in vocabulary]

        # check if it's spam or not_spam
        if label == "spam":
            for word in tokens:
                total_spam_words += 1

                if word in spam_word_counts:
                    spam_word_counts[word] += 1
                else:
                    spam_word_counts[word] = 1

        elif label == "not_spam":
            for word in tokens:
                total_not_spam_words += 1

                if word in not_spam_word_counts:
                    not_spam_word_counts[word] += 1
                else:
                    not_spam_word_counts[word] = 1

        else:
            raise ValueError(f'Unknown label: {label}')


    return spam_word_counts, total_spam_words, not_spam_word_counts, total_not_spam_words


def calculate_likelihood(word,
                         class_word_counts,
                         total_class_word,
                         vocabulary_size,
                         alpha=1.0):

    word_count = class_word_counts.get(word, 0)
    smoothed_word_count = word_count + alpha
    smoothed_total_word_count = total_class_word + (alpha * vocabulary_size)

    likelihood = smoothed_word_count / smoothed_total_word_count

    return likelihood


def calculate_class_prior(class_name, y_train):
    class_count = y_train.count(class_name) # count specific class
    training_set_size = len(y_train) # overall size of class

    class_prior = class_count/training_set_size


    return class_prior

def calculate_class_log_score(message,
                        class_prior,
                        class_word_counts,
                        total_class_words,
                        vocabulary,
                        vocabulary_size,
                        alpha=1.0):

    tokens = preprocessing(message)
    score = math.log(class_prior)

    for word in tokens:
        if word in vocabulary:
            word_likelihood = calculate_likelihood(word,
                                     class_word_counts,
                                     total_class_words,
                                     vocabulary_size,
                                     alpha=alpha)

            score += math.log(word_likelihood)


    return score


# Main classifer Class

class NaiveBayesClassifier:

    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def fit(self, x_train, y_train):
        # vocab
        self.vocabulary = build_vocabulary(x_train)
        self.vocabulary_set = set(self.vocabulary)
        self.vocabulary_size = len(self.vocabulary)
        # class prior
        self.spam_prior = calculate_class_prior("spam", y_train)
        self.not_spam_prior = calculate_class_prior("not_spam", y_train)

        # class words count
        (
        self.spam_word_counts,
        self.total_spam_words,
        self.not_spam_word_counts,
        self.total_not_spam_words
        ) = count_words_by_class(x_train, y_train, vocabulary=self.vocabulary_set)


        return self

    def predict(self, message):
        spam_score = calculate_class_log_score(message,
                        self.spam_prior,
                        self.spam_word_counts,
                        self.total_spam_words,
                        self.vocabulary_set,
                        self.vocabulary_size,
                        alpha=self.alpha)
        not_spam_score = calculate_class_log_score(message,
                        self.not_spam_prior,
                        self.not_spam_word_counts,
                        self.total_not_spam_words,
                        self.vocabulary_set,
                        self.vocabulary_size,
                        alpha=self.alpha)

        if spam_score > not_spam_score:
            return "spam"
        else:
            return "not_spam"




