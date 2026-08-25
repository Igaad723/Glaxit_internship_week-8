import pandas as pd

from model.config import INPUT_FILE, OUTPUT_FILE


def load_posts():
    data = pd.read_csv(INPUT_FILE)
    return data


def save_results(results):
    data = pd.DataFrame(results)
    data.to_csv(OUTPUT_FILE, index=False)

    print("Results saved successfully.")