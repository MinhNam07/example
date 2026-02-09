# Placeholder for ingest.py
import pandas as pd
import logging
import os

logger = logging.getLogger(__name__)

def load(path):
    if not os.path.exists(path):
        logger.error(f"File not found: {path}")
        raise FileNotFoundError
    
    df = pd.read_json(path, lines=True)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp")
    
    logger.info("Data successfully loaded and sorted")
    return df