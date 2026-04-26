from textblob import TextBlob
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.tag import pos_tag
import string


def analyze_sentiment(text):
    t = TextBlob(text)
    sentiment = t.sentiment.polarity
    return sentiment

def add_sentiment_label(sentiment):

    if sentiment > 0.2:
        sentiment = "positive"
    elif sentiment < -0.2:
        sentiment = "negative"
    else:
        sentiment = "neutral"
    return sentiment

def get_keywords(text):

    stop_words = set(stopwords.words('english'))
    tokens_with_pos = pos_tag(word_tokenize(text.lower()))
    filtered_tokens = [word for word, tag in tokens_with_pos if word not in stop_words and word not in string.punctuation
                       and (tag == "JJ" or tag == "NN")]
    return filtered_tokens

def generate_summary(spreads_df, top_keywords, card_frequency):
    summary = ""
    if not spreads_df.empty:
        av_sentiment = spreads_df["sentiment"].mean()
        if av_sentiment > 0.2:
            summary = "The overall sentiment is positive"
        elif av_sentiment < -0.2:
            summary = "The overall sentiment is negative"
        else:
            summary = "The overall sentiment is neutral"
        summary = f"{summary}. The most frequent card is: {card_frequency['card_name'].iloc[0]}."
        summary = f"{summary} Top 3 keywords: {', '.join(top_keywords[:3])}."
    else:
        pass
    return summary