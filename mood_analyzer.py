from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# VADER handles negation and contrast words such as "but" better than TextBlob.
_analyzer = SentimentIntensityAnalyzer()


def analyze_mood(text):
    # The compound score ranges from -1 (most negative) to +1 (most positive).
    compound = _analyzer.polarity_scores(text)["compound"]

    if compound >= 0.5:
        return "Very Happy 😀"
    elif compound >= 0.05:
        return "Happy 🙂"
    elif compound > -0.05:
        return "Neutral 😐"
    elif compound > -0.5:
        return "Sad 😢"
    else:
        return "Very Sad 😭"
