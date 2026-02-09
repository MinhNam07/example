# Sentiment Analysis Pipeline Assignment

## Objective
Build a Python pipeline to simulate streaming data ingestion, perform sentiment analysis, and visualise results.

## Structure
- `scripts/`: All processing scripts
- `data/sample_stream.jsonl`: Input file (simulated stream)
- `output/`: Results and plots
- `logs/`: Log files (optional)

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the main pipeline:
   ```bash
   cd scripts
   python3 main.py
   ```


## Notes
- Ensure NLTK corpora are downloaded before running:
   ```python
   import nltk
   nltk.download("vader_lexicon")
   ```

## Deliverables
- Output CSV file: `sentiment_results.csv`
- Three visualisation files:
   `sentiment_trend.png`
   `compound_hist.png`
   `label_counts.png`
- Log file: `pipeline.log`

