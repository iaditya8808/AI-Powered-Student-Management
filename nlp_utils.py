from textblob import TextBlob

#Sentiment Analysis Funtion
def analyze_sentiment(text: str): # test = user input
    blob = TextBlob(text) # passes to constructor
    polarity = blob.sentiment.polarity
    # POLRAITY [-1 and 1]
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Nuetral"

    return {
        "polarity": polarity, #float value [-1,1]
        "sentiment": sentiment # positive, negative, neutral
    }

# Smart Search Function (Basic NLP Matching)
def smart_search(students, query: str):
    query = query.lower() # Meera --> meera
    results = []

    for student in students:  # students is a local parameter
        if(query in student.name.lower() or query in student.course.lower()):
            results.append(student)

    return results