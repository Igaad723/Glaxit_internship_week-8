def clean_text(text):
    text = str(text).strip()
    return text


def check_sarcasm(text):
    sarcasm_words = [
        "yeah right",
        "great",
        "fantastic",
        "wonderful",
        "just what i needed",
        "amazing"
    ]

    text = text.lower()

    for word in sarcasm_words:
        if word in text:
            return True

    return False


def check_ambiguous(text):
    ambiguous_words = [
        "okay",
        "fine",
        "average",
        "not bad",
        "could be better",
        "acceptable"
    ]

    text = text.lower()

    for word in ambiguous_words:
        if word in text:
            return True

    return False