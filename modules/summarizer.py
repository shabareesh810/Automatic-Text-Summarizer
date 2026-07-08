def generate_summary(sentences, scores, percent=0.3):

    select_length = int(len(sentences) * percent)

    sorted_sentences = sorted(
        scores,
        key=scores.get,
        reverse=True
    )

    top_sentences = sorted_sentences[:select_length]

    summary = " ".join(top_sentences)

    return summary
