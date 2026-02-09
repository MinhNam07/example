# Placeholder for preprocess.py
import re
import logging
import pandas as pd

logger = logging.getLogger(__name__)

def clean(text):
    text = text.lower().strip()                             
    text = re.sub(r"http\S+|www\S+|https\S+", "", text)      
    text = re.sub(r"@\w+", "", text)                         
    text = re.sub(r"#", "", text)                           
    text = re.sub(r"[^a-z0-9\s']", " ", text)               
    tokens = re.findall(r"\b[a-z]+\b", text)
    return text, tokens

def process(df):
    df[['cleaned_text', 'tokens']] = df['text'].apply(lambda x: pd.Series(clean(x)))
    logger.info("Text cleaned successfully")
    return df