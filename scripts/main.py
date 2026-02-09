import argparse
import os
import logging

from ingest import load
from preprocess import process
from analyse import analyse, labels
from visualise import chart

# -------------------- ARGPARSE --------------------
parser = argparse.ArgumentParser(description="Sentiment Analysis Pipeline")

parser.add_argument(
    "--input",
    type=str,
    default="../data/sample_stream.jsonl",
    help="Path to input .jsonl file"
)

parser.add_argument(
    "--output",
    type=str,
    default="../output/",
    help="Directory for saving results"
)

parser.add_argument(
    "--log",
    type=str,
    default="../logs/pipeline.log",
    help="Path to log file"
)

args = parser.parse_args()

path = args.input
output_dir = args.output
log = args.log

# -------------------- CREATE FOLDERS --------------------
os.makedirs(os.path.dirname(log), exist_ok=True)
os.makedirs(output_dir, exist_ok=True)

# -------------------- LOGGING --------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(log),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("SentimentPipeline")

# -------------------- PIPELINE --------------------
def run_pipeline():

    logger.info("----- PIPELINE STARTED -----")

    # 1. Ingest
    df = load(path)

    # 2. Preprocess
    df = process(df)

    # 3. Analyse
    df = analyse(df)
    df = labels(df)

    # 4. Save CSV
    df.to_csv(os.path.join(output_dir, "sentiment_results.csv"), index=False)
    logger.info("CSV file saved")

    # 5. Visualise
    chart(df, output_dir)

    logger.info("----- PIPELINE FINISHED -----")


if __name__ == "__main__":
    run_pipeline()
