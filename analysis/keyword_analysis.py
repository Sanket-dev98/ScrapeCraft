from collections import Counter


def analyze_keywords(text_data):

    words = []

    for paragraph in text_data:

        paragraph = paragraph.lower()

        for word in paragraph.split():
            words.append(word)

    word_counts = Counter(words)

    top_keywords = word_counts.most_common(10)

    return top_keywords