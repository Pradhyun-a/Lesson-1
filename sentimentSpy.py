from textblob import TextBlob

history = []
positive_count = 0
negative_count = 0
neutral_count = 0

def analyze_sentiment(text):
    global positive_count, negative_count, neutral_count
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        positive_count += 1
        return "Positive"
    elif polarity < 0:
        negative_count += 1
        return "Negative"
    else:
        neutral_count += 1
        return "Neutral"

def show_stats():
    print("Positive:", positive_count)
    print("Negative:", negative_count)
    print("Neutral:", neutral_count)

def show_history():
    for item in history:
        print(item)

print("Welcome to Sentiment Spy! Type 'stats', 'history', 'reset', or 'exit'.")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "exit":
        show_stats()
        print("Goodbye!")
        break
    elif user_input.lower() == "stats":
        show_stats()
    elif user_input.lower() == "history":
        show_history()
    elif user_input.lower() == "reset":
        history.clear()
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        print("History and stats cleared.")
    else:
        sentiment = analyze_sentiment(user_input)
        history.append(user_input + " -> " + sentiment)
        print("Sentiment:", sentiment)
