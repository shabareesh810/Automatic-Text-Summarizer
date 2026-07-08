import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.stem import PorterStemmer

nltk.download('punkt')
nltk.download('stopwords')

def preprocess_text(text):

    sentences = sent_tokenize(text)

    stop_words = set(stopwords.words("english"))
    stemmer = PorterStemmer()

    cleaned_sentences = []

    for sentence in sentences:
        sentence = sentence.lower()
        sentence = sentence.translate(str.maketrans('', '', string.punctuation))
        words = word_tokenize(sentence)

        filtered_words = [
            stemmer.stem(word)
            for word in words
            if word not in stop_words
        ]

        cleaned_sentences.append(filtered_words)

    return sentences, cleaned_sentences
