from helpers.utils import check_sarcasm, check_ambiguous


def analyze_results(results):
    false_positive = 0
    sarcasm = 0
    ambiguous = 0

    print("\n========== Error Analysis ==========\n")

    for item in results:

        if item["Sentiment"] == "Positive" and check_sarcasm(item["Post"]):
            false_positive += 1
            sarcasm += 1

            print("False Positive:")
            print(item["Post"])
            print()

        elif check_sarcasm(item["Post"]):
            sarcasm += 1

            print("Sarcasm:")
            print(item["Post"])
            print()

        if check_ambiguous(item["Post"]):
            ambiguous += 1

            print("Ambiguous:")
            print(item["Post"])
            print()

    print("========== Summary ==========")
    print("Total Posts       :", len(results))
    print("False Positives   :", false_positive)
    print("Sarcasm Cases     :", sarcasm)
    print("Ambiguous Cases   :", ambiguous)