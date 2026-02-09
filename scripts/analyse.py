# Placeholder for analyse.py
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import pandas as pd
import logging

logger = logging.getLogger(__name__)
sia = SentimentIntensityAnalyzer()

def analyse(df):
    scores = df["cleaned_text"].apply(lambda x: sia.polarity_scores(x))
    scores_df = pd.DataFrame(list(scores))
    df = pd.concat([df, scores_df], axis=1)
    df["compound"] = df["compound"].astype(float)
    logger.info("VADER sentiment analysis complete")
    return df

def compound(compound):
    if compound >= 0.05:
        return "positive"
    elif compound <= -0.05:
        return "negative"
    else:
        return "neutral"

def labels(df):
    df["sentiment_label"] = df["compound"].apply(compound)
    logger.info("Sentiment labels generated")
    return df