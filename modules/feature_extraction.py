from sklearn.feature_extraction.text import TfidfVectorizer

def sentence_scores(sentences):

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(sentences)

    scores = matrix.sum(axis=1)

    sentence_score_dict = {
        sentences[i]: scores[i, 0]
        for i in range(len(sentences))
    }

    return sentence_score_dict
