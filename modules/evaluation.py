from rouge_score import rouge_scorer


def compression_ratio(original, summary):
    original_len = len(original.split())
    summary_len = len(summary.split())

    if original_len == 0:
        return 0

    ratio = (summary_len / original_len) * 100
    return round(ratio, 2)


def summary_length(summary):
    return len(summary.split())


def calculate_rouge(reference, generated):
    scorer = rouge_scorer.RougeScorer(
        ['rouge1', 'rouge2', 'rougeL'],
        use_stemmer=True
    )

    scores = scorer.score(reference, generated)

    return {
        "ROUGE-1": round(scores["rouge1"].fmeasure, 4),
        "ROUGE-2": round(scores["rouge2"].fmeasure, 4),
        "ROUGE-L": round(scores["rougeL"].fmeasure, 4)
    }