# Spam Detector

This project is a machine learning spam detector powered by Multinomial Naive Bayes. It classifies text messages into spam or ham (legitimate messages).

Everything is written in Python using only the standard library, from cleaning text and building the word list to training and testing the model.

## Overview

The process runs in four steps:

`Text Preprocessing -> Vocabulary -> Naive Bayes -> Prediction`

1. Text Preprocessing (`src/preprocessing.py`): Checks if a message has `ALL CAPS` words (3 or more letters) and adds a `tok_caps` tag, makes all text lowercase, replaces links (`tok_url`), money symbols (`tok_currency`), and 5+ digit numbers (`tok_phone`) with placeholder tags, removes other symbols, splits the text into words, and makes 2-word pairs (bigrams).
2. Vocabulary (`src/vocabulary.py`): Builds a sorted list of known words from the training messages. It keeps all single words and placeholder tags, plus 2-word pairs that show up in at least 2 training messages (`min_bigram_df=2`).
3. Naive Bayes (`src/naive_bayes.py`): Trains `NaiveBayesClassifier` using Laplace smoothing (`alpha=1.0`). It learns how common each class (`spam` and `not_spam`) is and how likely each word is to appear in each class.
4. Prediction (`src/naive_bayes.py`): Cleans a new message, keeps only words that are in the training vocabulary, calculates a score for both `spam` and `not_spam`, and picks the higher score.

## Model Details

Multinomial Naive Bayes works well here because it is simple, fast, and good for text. It uses how often words appear in spam and normal messages to guess which group a new message belongs to.

How the model works in `src/naive_bayes.py`:

1. Training messages are cleaned and turned into a word list (`build_vocabulary`), saved as a `set` (`vocabulary_set`) so lookups are fast.
2. `calculate_class_prior` finds the starting chance of `spam` and `not_spam` by checking how many training messages belong to each group.
3. `count_words_by_class` counts how many times each known word appears in `spam` and `not_spam` messages. `calculate_likelihood` adds `alpha=1.0` smoothing so a word that never appeared in one group does not make the score zero.
4. When checking a new message, the text goes through the same `preprocessing()` step.
5. `calculate_class_log_score` starts with `math.log(class_prior)` and adds `math.log(word_likelihood)` for each word found in `vocabulary_set`. Using `math.log` stops very small numbers from turning into zero when many word chances are combined.
6. `predict()` returns `"spam"` if the spam score is higher than the not-spam score, and `"not_spam"` otherwise.

## Evaluation Results

Running `main.py` on the test split (20% of unique messages, `random.Random(42)`) gives:

- Accuracy: 98.94%
- Precision: 96.83%
- Recall: 94.57%
- F1-Score: 95.69%

Confusion matrix (1,033 unique test messages):

| Actual / Predicted | Spam | Ham |
|---|---:|---:|
| Spam | TP: 122 | FN: 7 |
| Ham | FP: 4 | TN: 900 |

What these numbers mean:
- 122 spam messages were caught correctly.
- 7 spam messages were missed and marked as ham.
- 4 normal messages were wrongly marked as spam.
- 900 normal messages were marked correctly.

Accuracy shows how many messages were right overall. Precision shows that 96.83% of the messages marked as spam really were spam. Recall shows that the model caught 94.57% of all real spam messages. The F1-score (95.69%) combines precision and recall into one score.

## Project Structure

- `main.py` - Main script that loads the data, splits it, trains the model, and prints the test scores.
- `src/` - Core Python files:
  - `data_loader.py` - Reads `SMSSpamCollection` and changes `"ham"` to `"not_spam"`.
  - `data_split.py` - Removes duplicate messages and splits the data 80/20 while keeping the same spam-to-ham ratio.
  - `preprocessing.py` - Cleans text, adds tags (`tok_caps`, `tok_url`, `tok_currency`, `tok_phone`), and makes 2-word pairs.
  - `vocabulary.py` - Builds the list of single words and common 2-word pairs (`min_bigram_df=2`).
  - `naive_bayes.py` - Holds `NaiveBayesClassifier` and the math functions for priors, word chances, and log scores.
  - `evaluation.py` - Computes accuracy, confusion matrix, precision, recall, and F1-score.
  - `data_analysis.py` - Small helper functions for checking symbols and missed spam messages.
- `data/raw/sms+spam+collection/` - Holds `SMSSpamCollection` and the original dataset `readme`.
- `front-end/` - Holds `index.html` for the web page, plus empty `assets/`, `css/`, and `js/` folders.
- `app/` - Empty folder meant for backend web code later.
- `ERROR_ANALYSIS_REPORT.md` - Older notes on model errors from before duplicate removal, placeholder tags, and 2-word pairs were added.

## Setup and Running

Clone the repo and open the folder:

```bash
git clone https://github.com/r-samsondave/spam-detector-naive-bayes.git
cd spam-detector-naive-bayes
```

If you want a virtual environment (optional, since no extra packages are needed):

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Or on macOS/Linux:

```bash
source .venv/bin/activate
```

No `pip install` is needed because the code only uses Python's built-in modules (`re`, `random`, `math`, `collections`). Run the project with:

```bash
python main.py
```

## Usage

The web page in `front-end/index.html` is set up for this flow:

1. Open the Spam Detector application.
2. Enter a message in the input box (up to 1000 characters).
3. Click the Submit button.
4. The machine learning model checks the message.
5. The page shows whether the message is spam or ham.

Right now, `front-end/index.html` only has the HTML form and result area, and `front-end/js/`, `front-end/css/`, and `app/` are empty. Until the web backend and JavaScript are added, you run the model through `python main.py`.

## Dataset

This project uses SMS Spam Collection v.1 (`data/raw/sms+spam+collection/SMSSpamCollection`), explained in `data/raw/sms+spam+collection/readme`:

- 5,574 English SMS messages total: 4,827 ham (86.6%) and 747 spam (13.4%).
- Each line has a label (`ham` or `spam`), a tab, and the message text.
- Collected by Tiago Agostinho de Almeida and Jose Maria Gomez Hidalgo from Grumbletext, Caroline Tag's PhD thesis, the NUS SMS Corpus, and SMS Spam Corpus v.0.1 Big (listed in Almeida et al., ACM DOCENG'11, and `http://www.dt.fee.unicamp.br/~tiago/smsspamcollection/`).

There is no download script in this repo, so the exact site used to download the local file is not recorded. Before training, `src/data_split.py` removes exact duplicate messages so the same message does not appear in both training and testing.

## Limitations

Problems seen in the code and test results:
- The model missed 7 spam messages (FN) and marked 4 normal messages as spam (FP) on the test set.
- Recall (94.57%) is lower than precision (96.83%), which means some spam messages still get through.
- These scores are from the 1,033 unique messages in the 80/20 test split and do not guarantee the same results on new real-world messages.
- Words not seen during training are skipped in `calculate_class_log_score`, so unknown words do not help the prediction.
- 2-word pairs that appear in fewer than 2 training messages are left out, and phrases of 3 or more words are not used.
- Because there are many more `not_spam` words than `spam` words in the training data, using `alpha=1.0` affects the two groups unevenly.

General limits of this method:
- The model relies on words from the 2011 SMS dataset, so it may miss newer spam styles or messages from other apps.
- Typos, altered spellings (like replacing letters with numbers), or disguised words can slip past exact word matching and regex rules.
- Because Naive Bayes looks at words and 2-word pairs separately, it does not understand full sentence meaning or context.

## Future Improvements

- Connect `app/` and `front-end/js/` so `front-end/index.html` can send messages to `NaiveBayesClassifier` and show live results.
- Improve text cleaning with character-level patterns or spelling fixes to catch disguised spam and unknown words.
- Try different word weights (like TF-IDF), other n-gram sizes, and different `alpha` values.
- Test other models such as Complement Naive Bayes, Logistic Regression, or Linear SVM.
- Test the model on newer and more varied message datasets.
