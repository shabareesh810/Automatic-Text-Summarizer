from modules.loader import load_text
from modules.preprocess import preprocess_text
from modules.nlp_processing import analyze_text
from modules.feature_extraction import sentence_scores
from modules.summarizer import generate_summary
from modules.evaluation import compression_ratio, summary_length, calculate_rouge

from langdetect import detect


# -------------------------------
# Load Text
# -------------------------------
text = load_text("datasets/sample1.txt")

# -------------------------------
# Language Detection
# -------------------------------
language = detect(text)

# -------------------------------
# Preprocessing
# -------------------------------
sentences, cleaned = preprocess_text(text)

# -------------------------------
# NLP Analysis
# -------------------------------
pos_tags, entities = analyze_text(text)

# -------------------------------
# Feature Extraction
# -------------------------------
scores = sentence_scores(sentences)

# -------------------------------
# Generate Summary
# -------------------------------
summary = generate_summary(sentences, scores)

# -------------------------------
# Evaluation
# -------------------------------
ratio = compression_ratio(text, summary)
length = summary_length(summary)
rouge_scores = calculate_rouge(text, summary)

# -------------------------------
# Output Section
# -------------------------------

print("\n==============================")
print("       NLP SUMMARIZATION       ")
print("==============================")

print("\n--- DETECTED LANGUAGE ---")
print(language)

print("\n--- GENERATED SUMMARY ---\n")
print(summary)

print("\n--- EVALUATION METRICS ---")
print(f"Compression Ratio: {ratio}%")
print(f"Summary Length: {length} words")

print("\nROUGE Scores:")
for metric, score in rouge_scores.items():
    print(f"{metric}: {score}")

print("\n--- NAMED ENTITIES DETECTED ---")
print(entities)