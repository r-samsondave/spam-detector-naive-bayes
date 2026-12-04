# Project Context — Spam Detector

## Product
This repository contains a machine-learning spam message detector powered by a Multinomial Naive Bayes classifier. The application classifies a text message as **Spam** or **Ham** (legitimate message).

The intended basic user flow is:
1. The user enters a message in the interface.
2. The user submits the message.
3. The application sends the message through the model's prediction path.
4. The interface presents the predicted class clearly.

The interface must not imply that it understands intent perfectly or guarantees detection of every spam message.

## Model Pipeline
The project's model pipeline is:

**Text preprocessing → Vocabulary → Naive Bayes → Prediction**

In `src/`:
- `src/preprocessing.py` detects `ALL CAPS` words (3+ letters) with `tok_caps`, lowercases text, replaces URLs (`tok_url`), currency symbols (`tok_currency`), and 5+ digit numbers (`tok_phone`), strips remaining punctuation, splits into words, and extracts 2-word bigrams.
- `src/vocabulary.py` builds a sorted vocabulary of all unigrams (including placeholder tokens) and bigrams with document frequency >= 2 (`min_bigram_df=2`).
- `src/naive_bayes.py` trains `NaiveBayesClassifier` with Laplace smoothing (`alpha=1.0`), computes class priors (`spam`, `not_spam`) and word likelihoods, skips unseen/out-of-vocabulary tokens during scoring, sums log probabilities, and predicts the class with the higher score.

The frontend must display or explain this pipeline consistently with the actual source code. Inspect the implementation before describing details.

## Reported Evaluation Results
Verified by running `main.py` on the deduplicated, stratified 80/20 test split (`random.Random(42)`):

| Metric | Result |
|---|---:|
| Accuracy | 98.94% |
| Precision | 96.83% |
| Recall | 94.57% |
| F1-score | 95.69% |

Confusion matrix:

| Actual / Predicted | Spam | Ham |
|---|---:|---:|
| Spam | TP: 122 | FN: 7 |
| Ham | FP: 4 | TN: 900 |

This represents 1,033 unique evaluated messages: 129 spam and 904 ham. Treat these as test-set evaluation results, not as a guarantee of real-world performance. If the evaluation script or output changes, verify and update the documentation rather than silently retaining stale numbers.

## Known Error Observations
- Seven spam messages were classified as ham in the evaluation.
- Four legitimate messages were classified as spam.
- Recall is lower than precision in the evaluation results, so missed spam is an observed area to investigate.
- The model's performance on a test set may differ from performance on new real-world messages.
- Unseen (out-of-vocabulary) words are skipped in `calculate_class_log_score` (`src/naive_bayes.py`), bigrams with document frequency < 2 are excluded (`src/vocabulary.py`), and `not_spam` has more tokens than `spam` under uniform `alpha=1.0` smoothing.

## Repository Context
Verified repository structure:
- `app/` — currently empty; reserved for backend application code.
- `data/raw/sms+spam+collection/` — contains `SMSSpamCollection` and `readme`.
- `docs/` — project context, frontend role, design system, architecture, development rules, workflow, progress, and decisions.
- `front-end/` — contains `index.html` and currently empty `assets/`, `css/`, and `js/` directories.
- `src/` — Python modules (`data_analysis.py`, `data_loader.py`, `data_split.py`, `evaluation.py`, `naive_bayes.py`, `preprocessing.py`, `vocabulary.py`).
- `.gitignore`, `AGENTS.md`, `main.py`, `README.md`.

**Always inspect the current repository before documenting paths or editing files.**

The frontend is currently being developed with **HTML, CSS, and JavaScript**. Do not assume a React or TypeScript migration has happened.

## Dataset Source
Local dataset documentation in `data/raw/sms+spam+collection/readme` identifies the dataset as **SMS Spam Collection v.1** (5,574 English SMS messages: 4,827 ham and 747 spam), compiled by Tiago Agostinho de Almeida and José María Gómez Hidalgo, with a corpus page at `http://www.dt.fee.unicamp.br/~tiago/smsspamcollection/` and license/disclaimer terms included in that `readme`. There is no download script in the repository, so the specific distribution mirror used to download the local archive remains undocumented.

## Product Design Intent
The interface should feel like a focused, trustworthy machine-learning tool. It should make the primary action—submitting a message for classification—easy to find, while making model information and performance available without competing with the main task.

Do not invent product claims, live model capabilities, real-time guarantees, or backend behavior. Confirm the actual interaction and integration path in code.
