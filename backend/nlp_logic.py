import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')

sentiment_analyzer = SentimentIntensityAnalyzer()

emoji_sentiments = {
    "😀": 1,  
    "😂": 1,
    "😊": 1,
    "😍": 1,
    "😢": -1,  
    "😡": -1,
    "😅": 0.5,
    "😐": 0    
}

def analyze_sentiment(message):
    """
    Analyze sentiment from text + emojis.
    Returns numeric scores and final sentiment label.
    """

    emojis_found = [c for c in message if c in emoji_sentiments]

    text_score = sentiment_analyzer.polarity_scores(message)['compound']

    if text_score >= 0.05:
        text_sentiment = 1
    elif text_score <= -0.05:
        text_sentiment = -1
    else:
        text_sentiment = 0

    if emojis_found:
        emoji_sentiment_value = sum([emoji_sentiments[e] for e in emojis_found]) / len(emojis_found)
    else:
        emoji_sentiment_value = 0

    combined_score = (text_sentiment + emoji_sentiment_value) / 2

    if combined_score > 0.3:
        final_sentiment = "positive"
    elif combined_score < -0.3:
        final_sentiment = "negative"
    elif 0 < combined_score <= 0.3:
        final_sentiment = "nervous"
    else:
        final_sentiment = "neutral"

    return {
        "text": message,
        "emojis": emojis_found,
        "text_sentiment_score": text_sentiment,
        "emoji_sentiment_score": emoji_sentiment_value,
        "combined_score": combined_score,
        "final_sentiment": final_sentiment
    }
