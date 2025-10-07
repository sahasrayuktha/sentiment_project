# sentiment_analyzer.py
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import sys
import csv
import os

def analyze_text(text, analyzer):
    vs = analyzer.polarity_scores(text)
    compound = vs['compound']  # between -1 (neg) and +1 (pos)
    if compound >= 0.05:
        label = 'Positive'
    elif compound <= -0.05:
        label = 'Negative'
    else:
        label = 'Neutral'
    return label, compound

def interactive_mode():
    analyzer = SentimentIntensityAnalyzer()
    print("Interactive mode: type a sentence and press Enter (empty line to quit).")
    while True:
        text = input("> ").strip()
        if text == "":
            print("Exiting interactive mode.")
            break
        label, score = analyze_text(text, analyzer)
        print(f"Sentiment: {label}    compound={score:.3f}\n")

def batch_mode(input_file, output_file='results.csv'):
    if not os.path.exists(input_file):
        print(f"Error: input file '{input_file}' not found.")
        return
    analyzer = SentimentIntensityAnalyzer()
    with open(input_file, encoding='utf-8') as fin, \
         open(output_file, 'w', newline='', encoding='utf-8') as fout:
        writer = csv.writer(fout)
        writer.writerow(['text', 'sentiment', 'compound'])
        for line in fin:
            text = line.strip()
            if not text:
                continue
            label, score = analyze_text(text, analyzer)
            writer.writerow([text, label, f"{score:.3f}"])
    print(f"Done. Results saved to: {output_file}")

if __name__ == '__main__':
    # Usage:
    # 1) Interactive: python sentiment_analyzer.py
    # 2) Batch:       python sentiment_analyzer.py headlines.txt
    if len(sys.argv) == 1:
        interactive_mode()
    elif len(sys.argv) == 2:
        batch_mode(sys.argv[1])
    else:
        print("Usage:\n  python sentiment_analyzer.py\n  python sentiment_analyzer.py headlines.txt")
