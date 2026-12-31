from textblob import TextBlob

print("======================================")
print("     PRODUCT REVIEW SENTIMENT ANALYZER")
print("======================================")

total = int(input("Enter the number of reviews: "))

positive = 0
negative = 0
neutral = 0

for count in range(1, total + 1):

    print("\nReview", count, ":")
    customer_review = input("Enter your review: ")

    result = TextBlob(customer_review)
    score = result.sentiment.polarity

    print("Polarity Score:", round(score, 2))

    if score > 0:
        print("Review Type: Positive")
        positive += 1

    elif score < 0:
        print("Review Type: Negative")
        negative += 1

    else:
        print("Review Type: Neutral")
        neutral += 1

print("\n========== FINAL REPORT ==========")
print("Number of Reviews:", total)
print("Positive Feedback:", positive)
print("Negative Feedback:", negative)
print("Neutral Feedback:", neutral)
print("==================================")