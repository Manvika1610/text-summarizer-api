import heapq
import nltk
import string

from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize

# Ensure required NLTK resources are available.
try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

try:
    nltk.data.find("corpora/stopwords")
except LookupError:
    nltk.download("stopwords")

STOPWORDS = set(stopwords.words("english"))


def summarize_text(text: str, min_sentences: int = 3, max_sentences: int = 5) -> str:
    sentences = sent_tokenize(text)
    if len(sentences) <= min_sentences:
        return " ".join(sentences)

    words = word_tokenize(text.lower())
    frequency = {}
    for word in words:
        if word in string.punctuation:
            continue
        if word in STOPWORDS:
            continue
        frequency[word] = frequency.get(word, 0) + 1

    if not frequency:
        return " ".join(sentences[:max_sentences])

    max_freq = max(frequency.values())
    for word in frequency:
        frequency[word] /= max_freq

    sentence_scores = {}
    for sentence in sentences:
        sentence_words = word_tokenize(sentence.lower())
        for word in sentence_words:
            if word in frequency:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + frequency[word]

    summary_sentences = heapq.nlargest(max_sentences, sentence_scores, key=sentence_scores.get)
    selected = [sentence for sentence in sentences if sentence in set(summary_sentences)]
    selected = selected[:max_sentences]

    if len(selected) < min_sentences:
        selected = sentences[:min_sentences]

    return " ".join(selected)
