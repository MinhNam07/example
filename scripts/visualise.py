# Placeholder for visualise.py
import matplotlib.pyplot as plt
import seaborn as sns
import os
import logging

logger = logging.getLogger(__name__)

def chart(df, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    # Trend
    plt.figure(figsize=(10,4))
    plt.plot(df['timestamp'], df['compound'], marker='o', markersize=5)
    plt.title("Sentiment Trend Over Time")
    plt.xlabel("Time")
    plt.ylabel("Compound Score")
    plt.tight_layout()
    plt.savefig(f"{output_dir}sentiment_trend.png", dpi=150)
    plt.close()

    # Distribution
    plt.figure(figsize=(6,4))
    sns.histplot(df['compound'], bins=30, kde=True)
    plt.title("Compound Score Distribution")
    plt.tight_layout()
    plt.savefig(f"{output_dir}compound_hist.png", dpi=150)
    plt.close()

    # Counts
    plt.figure(figsize=(5,4))
    sns.countplot(y='sentiment_label', data=df,order=['positive','neutral','negative'])
    plt.title("Sentiment Label Counts")
    plt.tight_layout()
    plt.savefig(f"{output_dir}label_counts.png", dpi=150)
    plt.close()

    logger.info("All visualisations saved successfully")