# Week 8 – Evaluation and Error Analysis

## Glaxit Internship – AI Domain

This project is part of my **Week 8 Glaxit Internship task**. The main purpose of this week was to evaluate a sentiment prediction system and look more closely at the cases where the model may not give a reliable result.

Instead of only checking whether the model can predict Positive, Negative, or Neutral sentiment, I focused on questions like:

* How confident is the model about its prediction?
* What happens when the confidence is low?
* Can the system identify possible sarcastic statements?
* Can it identify statements that are difficult to classify because they are ambiguous?
* Can the sentiment model be accessed through an API?

The project uses **Sentence Transformers** and the `all-MiniLM-L6-v2` model. It compares the meaning of a post with the three sentiment labels using cosine similarity.

---

# 1. Project Overview

The system takes posts from a CSV file and predicts their sentiment.

There are three possible sentiment classes:

* **Positive**
* **Negative**
* **Neutral**

For each post, the program generates a sentence embedding and compares it with embeddings for the three sentiment labels.

The label with the highest similarity score is selected as the prediction.

For example:

```text
Post:
I really enjoyed using this app.

Possible labels:
Positive
Negative
Neutral

Result:
Positive
```

Along with the prediction, the system also produces a confidence score.

A confidence threshold of **0.70** is used:

```text
Confidence >= 0.70
        ↓
    Accepted

Confidence < 0.70
        ↓
    Uncertain
```

This allows uncertain predictions to be separated from the predictions that the system considers more reliable.

---

# 2. Main Objectives

The main objectives of this project are:

1. Evaluate the existing sentiment prediction process.
2. Predict Positive, Negative, and Neutral sentiment.
3. Generate a similarity-based confidence score.
4. Filter predictions using a confidence threshold.
5. Identify possible false positives.
6. Identify possible sarcasm.
7. Identify ambiguous statements.
8. Save the evaluation results in a CSV file.
9. Provide a FastAPI endpoint for individual predictions.
10. Keep the project organized into separate modules.

---

# 3. Technologies Used

The project is written in **Python**.

The main technologies and libraries used are:

| Technology            | Purpose                       |
| --------------------- | ----------------------------- |
| Python                | Main programming language     |
| Sentence Transformers | Generate sentence embeddings  |
| all-MiniLM-L6-v2      | Text embedding model          |
| PyTorch               | Used by Sentence Transformers |
| Pandas                | Read and write CSV files      |
| FastAPI               | Create the prediction API     |
| Uvicorn               | Run the FastAPI server        |

---

# 4. How the System Works

The project follows a simple pipeline.

```text
                 posts.csv
                     |
                     v
              Load the dataset
                     |
                     v
             Read each post
                     |
                     v
          Generate text embedding
                     |
                     v
       Compare with sentiment labels
                     |
          -----------------------
          |         |           |
       Positive  Negative    Neutral
          |         |           |
          ---------+-------------
                    |
                    v
          Select highest similarity
                    |
                    v
           Generate confidence
                    |
                    v
          Apply 0.70 threshold
                    |
          -------------------
          |                 |
       Accepted          Uncertain
          |                 |
          -----------+-------
                    |
                    v
             Save CSV results
                    |
                    v
              Error Analysis
```

---

# 5. Sentiment Prediction Approach

## Sentence Embeddings

The project uses:

```text
all-MiniLM-L6-v2
```

from Sentence Transformers.

A sentence embedding converts text into a numerical representation.

For example:

```text
"I really enjoyed this app."
```

is converted into an embedding that represents the semantic meaning of the sentence.

The same model is used to create embeddings for:

```text
Positive
Negative
Neutral
```

The program then compares the post embedding with these three label embeddings.

---

# 6. Cosine Similarity

The system uses **cosine similarity** to compare the embeddings.

Conceptually:

```text
Post Embedding
      |
      +----> Positive similarity
      |
      +----> Negative similarity
      |
      +----> Neutral similarity
```

The highest similarity is selected.

For example, if the similarity scores were:

```text
Positive = 0.82
Negative = 0.31
Neutral  = 0.54
```

the prediction would be:

```text
Sentiment: Positive
Confidence: 0.82
```

The project uses the highest similarity score as its confidence value.


---

# 7. Confidence Filtering

One of the main parts of the Week 8 task is confidence filtering.

The threshold used in the project is:

```text
0.70
```

The logic is:

```python
if confidence >= 0.70:
    status = "Accepted"
else:
    status = "Uncertain"
```

This means that the system does not automatically treat every prediction as reliable.

For example:

```text
Prediction: Positive
Confidence: 0.86
Status: Accepted
```

while:

```text
Prediction: Neutral
Confidence: 0.61
Status: Uncertain
```

The second result can then be reviewed manually.

---

# 8. Error Analysis

The main purpose of the error-analysis part is to find difficult examples.

The project currently checks three main areas:

### 8.1 False Positives

A false positive can happen when the system predicts a positive sentiment even though the actual meaning is negative.

For example:

```text
"Great, my phone died again."
```

The word **"Great"** looks positive, but the complete sentence is clearly negative.

---

### 8.2 Sarcasm

Sarcasm is difficult for sentiment systems because the words and the actual meaning can be opposite.

Examples included in the dataset are:

```text
"Yeah right, this is the best internet ever."
```

and:

```text
"Wonderful, another software update that broke everything."
```

The words:

```text
great
fantastic
wonderful
amazing
```

can normally indicate positive sentiment.

However, in a sarcastic sentence they can be used to express frustration or negativity.

For this project, sarcasm detection is handled using a small list of phrases.

---

### 8.3 Ambiguous Statements

Some statements do not clearly express strong positive or negative sentiment.

Examples include:

```text
"The product is average."
```

```text
"Could be better."
```

```text
"The quality is fine."
```

```text
"It is acceptable for the price."
```

These statements can be difficult because their meaning depends on context.

The project uses a small list of ambiguous phrases to identify these cases.

---

# 9. Dataset

The project uses:

```text
data/posts.csv
```

The dataset contains **30 posts**.

Each post has an actual sentiment label.

The main columns are:

```text
Post
Actual Sentiment
```

The dataset contains a mixture of:

* Positive examples
* Negative examples
* Neutral examples
* Sarcastic examples
* Ambiguous examples

This makes it more useful for the Week 8 evaluation task than using only simple examples.

---

# 10. Project Structure

The project is organized as follows:

```text
Week-8_Glaxit-Internship/
│
├── app.py
├── requirements.txt
│
├── data/
│   └── posts.csv
│
├── helpers/
│   ├── api.py
│   ├── dataset.py
│   └── utils.py
│
└── model/
    ├── confidence_filter.py
    ├── config.py
    ├── error_analysis.py
    └── sentiment_model.py
```

---

# 11. File Descriptions

## app.py

This is the main file of the project.

It:

1. Loads the dataset.
2. Reads each post.
3. Calls the sentiment model.
4. Gets the prediction and confidence.
5. Applies the confidence filter.
6. Stores the results.
7. Saves the output CSV.
8. Runs error analysis.

In simple terms, this file connects all the other parts of the project.

---

## data/posts.csv

This is the input dataset.

It contains the posts that are evaluated by the system.

Example:

```text
Post,Actual Sentiment
I love this phone.,Positive
Worst service ever.,Negative
The movie was okay.,Neutral
```

---

## helpers/dataset.py

This file handles the dataset.

It uses Pandas to:

* Load `posts.csv`
* Convert the results into a DataFrame
* Save the prediction results

The output is saved as:

```text
data/sentiment_output.csv
```

---

## helpers/utils.py

This file contains small helper functions.

It includes:

### `clean_text()`

Used for basic text cleaning.

### `check_sarcasm()`

Checks whether a post contains phrases from the sarcasm list.

### `check_ambiguous()`

Checks whether a post contains phrases from the ambiguity list.

---

## helpers/api.py

This file contains the FastAPI application.

It provides three routes:

```text
/
```

```text
/health
```

```text
/predict
```

---

## model/config.py

This file stores the main configuration values.

For example:

```python
MODEL_NAME = "all-MiniLM-L6-v2"
INPUT_FILE = "data/posts.csv"
OUTPUT_FILE = "data/sentiment_output.csv"
CONFIDENCE_THRESHOLD = 0.70
```

Keeping these values in one file makes the project easier to modify.

---

## model/sentiment_model.py

This is the main sentiment model file.

It:

1. Loads Sentence Transformer.
2. Loads the `all-MiniLM-L6-v2` model.
3. Creates embeddings for Positive, Negative, and Neutral.
4. Converts an input post into an embedding.
5. Calculates cosine similarity.
6. Selects the highest score.
7. Returns sentiment and confidence.

---

## model/confidence_filter.py

This file handles the confidence threshold.

It checks the confidence score and returns:

```text
Accepted
```

or:

```text
Uncertain
```

The threshold is:

```text
0.70
```

---

## model/error_analysis.py

This file performs the error analysis.

It checks the prediction results and counts:

* False positives
* Sarcasm cases
* Ambiguous cases

The results are printed in the terminal.

---

## requirements.txt

This file contains the packages required to run the project.

Typical packages used by this project include:

```text
pandas
sentence-transformers
torch
transformers
fastapi
uvicorn
```

---

# 12. Installation

## Step 1 – Open the Project

Open the project folder in VS Code.

The terminal should be opened at the project root:

```text
Week-8_Glaxit-Internship
```

---

## Step 2 – Create a Virtual Environment

Run:

```bash
python -m venv venv
```

---

## Step 3 – Activate the Environment

On Windows:

```bash
venv\Scripts\activate
```

After activation, the terminal should show something similar to:

```text
(venv)
```

---

## Step 4 – Install Requirements

Run:

```bash
pip install -r requirements.txt
```

This installs the libraries needed by the project.

---

# 13. Running the Evaluation

After installing everything, run:

```bash
python app.py
```

The program will:

1. Load the dataset.
2. Process the posts.
3. Predict sentiment.
4. Calculate confidence.
5. Apply the confidence filter.
6. Save the results.
7. Run error analysis.

The output file will be:

```text
data/sentiment_output.csv
```

---

# 14. First Model Run

When the Sentence Transformer model is used for the first time, the required model files may need to be downloaded.

The project uses:

```text
all-MiniLM-L6-v2
```

Therefore, the first run can take longer than later runs.

An internet connection may be required during the initial model setup.

---

# 15. Output File

After running:

```bash
python app.py
```

the project generates:

```text
data/sentiment_output.csv
```

The output contains information such as:

```text
Post
Actual Sentiment
Predicted Sentiment
Confidence
Status
```

For example:

```text
Post:
I really enjoyed using this app.

Actual Sentiment:
Positive

Predicted Sentiment:
Positive

Confidence:
0.XX

Status:
Accepted
```

The exact confidence value depends on the model output.

---

# 16. Running the FastAPI Server

The project also includes an API.

Start the server with:

```bash
uvicorn helpers.api:app --reload
```

If everything is working correctly, Uvicorn will start the FastAPI application.

The API can then be tested using the browser, FastAPI Swagger documentation, or an API client.

---

# 17. API Endpoints

## Home

### Request

```text
GET /
```

### Purpose

Checks whether the API application is running.

### Example Response

```json
{
    "message": "Week 8 Evaluation API is Running"
}
```

---

## Health Check

### Request

```text
GET /health
```

### Purpose

Used as a simple health check.

### Example Response

```json
{
    "status": "OK"
}
```

---

## Sentiment Prediction

### Request

```text
POST /predict
```

### Request Body

```json
{
    "text": "I really enjoyed using this app."
}
```

### Example Response

```json
{
    "text": "I really enjoyed using this app.",
    "sentiment": "Positive",
    "confidence": 0.XX,
    "status": "Accepted"
}
```

The actual confidence score will depend on the model's output.

---

# 18. Testing the API

After starting the server:

```bash
uvicorn helpers.api:app --reload
```

open:

```text
/docs
```

The FastAPI documentation can be used to test the available endpoints.

For example, select:

```text
POST /predict
```

and provide:

```json
{
    "text": "The battery life is terrible."
}
```

Then click **Execute**.

The API will return the predicted sentiment, confidence, and status.

---

# 19. Example Test Cases

### Test Case 1 – Clearly Positive

```text
Input:
This laptop is excellent.
```

Expected type of result:

```text
Positive
```

---

### Test Case 2 – Clearly Negative

```text
Input:
The battery life is terrible.
```

Expected type of result:

```text
Negative
```

---

### Test Case 3 – Neutral

```text
Input:
The product is average.
```

Expected type of result:

```text
Neutral
```

This is also an example of an ambiguous statement.

---

### Test Case 4 – Sarcasm

```text
Input:
Great, my phone died again.
```

The word "Great" looks positive, but the complete sentence is negative.

This is exactly the type of example that makes sentiment analysis more difficult.

---

### Test Case 5 – Another Sarcastic Example

```text
Input:
Wonderful, another software update that broke everything.
```

Again, the word "Wonderful" is positive on its own, but the complete sentence expresses frustration.

---

# 20. Error Analysis Output

The error-analysis module prints information about difficult cases.

The output includes counts such as:

```text
========== Error Analysis ==========

False Positive:
...

Sarcasm:
...

Ambiguous:
...

========== Summary ==========
Total Posts       : ...
False Positives   : ...
Sarcasm Cases     : ...
Ambiguous Cases   : ...
```

This makes it easier to see which types of examples the system may struggle with.

---

# 21. Important Project Issue

During my review of the project, I found one small issue in the current code.

In `app.py`, the prediction is stored using:

```python
"Predicted Sentiment"
```

However, `error_analysis.py` checks:

```python
item["Sentiment"]
```

These two names do not match.

The safer version should use:

```python
item["Predicted Sentiment"]
```

instead of:

```python
item["Sentiment"]
```

This should be fixed before the final execution of the complete error-analysis process.

---

# 22. Current Limitations

There are a few limitations in the current version of the project.

### Small Dataset

The dataset contains only 30 posts, so it is mainly useful for learning and demonstration.

### Simple Sarcasm Detection

The sarcasm detector uses a small list of phrases.

It will not detect every type of sarcasm.

### Simple Ambiguity Detection

The ambiguity detector also uses a fixed list of phrases.

It does not understand the complete context of a sentence.

### Confidence Is Not a Probability

The confidence value is based on cosine similarity.

It should not be interpreted as a true probability that the prediction is correct.

### No Automatic Classification Metrics

The current project focuses more on confidence filtering and error analysis.

Metrics such as:

```text
Accuracy
Precision
Recall
F1-score
Confusion Matrix
```

could be added in a future version.

---

# 23. Possible Future Improvements

If I continue improving this project, I would like to:

1. Fix the field-name issue in `error_analysis.py`.
2. Add accuracy, precision, recall, and F1-score.
3. Generate a confusion matrix.
4. Use a larger dataset.
5. Improve sarcasm detection.
6. Improve ambiguity detection using context.
7. Add better API input validation.
8. Add exception handling.
9. Add automated tests.
10. Create a separate report of uncertain predictions.
11. Improve the confidence calculation so it is better calibrated.
12. Add a human-review process for uncertain predictions.

---

# 24. What I Learned

This task helped me understand that building an AI model is not only about getting a prediction.

It is also important to check:

* whether the prediction is reliable,
* how confident the model is,
* what kind of mistakes it makes,
* why those mistakes happen,
* and how uncertain results can be handled.

I also got more practical experience with sentence embeddings, cosine similarity, Python project organization, CSV processing, rule-based NLP, confidence filtering, and FastAPI.

The sarcasm examples were especially useful because they showed me that simply looking at positive or negative words is not always enough to understand the actual sentiment of a sentence.

---

# 25. Conclusion

This Week 8 project extends the sentiment system by adding evaluation and error analysis.

The system can:

* Load sentiment data from a CSV file.
* Generate sentiment predictions.
* Compare text using sentence embeddings.
* Calculate a similarity-based confidence score.
* Mark predictions as Accepted or Uncertain.
* Identify possible sarcasm.
* Identify ambiguous statements.
* Save the results to a CSV file.
* Provide sentiment prediction through FastAPI.

The project is intentionally kept simple and modular so that each part can be understood and tested separately.

The main thing I learned from this task is that an AI system should not only produce an answer; it should also give us a way to understand when that answer may not be reliable.

---

# 26. Quick Commands

### Create virtual environment

```bash
python -m venv venv
```

### Activate environment

```bash
venv\Scripts\activate
```

### Install packages

```bash
pip install -r requirements.txt
```

### Run evaluation

```bash
python app.py
```

### Run API

```bash
uvicorn helpers.api:app --reload
```

### Open API documentation

```text
http://127.0.0.1:8000/docs
```

---

# 27. Final Project Structure

```text
Week-8_Glaxit-Internship/
│
├── app.py
├── requirements.txt
│
├── data/
│   ├── posts.csv
│   └── sentiment_output.csv
│
├── helpers/
│   ├── api.py
│   ├── dataset.py
│   └── utils.py
│
└── model/
    ├── confidence_filter.py
    ├── config.py
    ├── error_analysis.py
    └── sentiment_model.py
```

This structure keeps the project easy to navigate and makes it clear which files are responsible for the dataset, model, API, filtering, and error analysis.
