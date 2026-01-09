# ---------------------------------------------
# 💬 SENTIMENT ANALYSIS using TextBlob
# ---------------------------------------------

from textblob import TextBlob
import pandas as pd
import numpy as np

# 🔹 Step 1: Load the Preprocessed Dataset
file_path = "Preprocessed_Mobile_Brand_Comparison.xlsx"  # make sure it's in the same folder
df = pd.read_excel(file_path)

print("✅ Dataset Loaded Successfully!")
print("Number of Reviews:", len(df))

# 🔹 Step 2: Define a Function for Sentiment Analysis
def analyze_sentiment(text):
    blob = TextBlob(str(text))
    polarity = blob.sentiment.polarity  # ranges from -1 (negative) to +1 (positive)
    if polarity > 0.1:
        sentiment = "Positive"
    elif polarity < -0.1:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    return pd.Series([polarity, sentiment])

# 🔹 Step 3: Apply Sentiment Analysis on Review Columns
# (You can adjust this based on which columns have customer text)
df[['polarity_review_x', 'sentiment_review_x']] = df['customer_review_x'].apply(analyze_sentiment)
df[['polarity_review_y', 'sentiment_review_y']] = df['customer_review_y'].apply(analyze_sentiment)

# 🔹 Step 4: Optional — Add Emojis for Fun 😊
def sentiment_emoji(label):
    if label == "Positive":
        return "😊"
    elif label == "Negative":
        return "😡"
    else:
        return "😐"

df['emoji_x'] = df['sentiment_review_x'].apply(sentiment_emoji)
df['emoji_y'] = df['sentiment_review_y'].apply(sentiment_emoji)

# 🔹 Step 5: Display a Quick Summary
print("\nSentiment Distribution (Review X):")
print(df['sentiment_review_x'].value_counts())
print("\nSentiment Distribution (Review Y):")
print(df['sentiment_review_y'].value_counts())

# 🔹 Step 6: Save Updated Dataset
output_file = "Sentiment_Analyzed_Mobile_Brand_Comparison.xlsx"
df.to_excel(output_file, index=False)
print(f"\n🎉 Sentiment analysis complete! Saved as '{output_file}'")
