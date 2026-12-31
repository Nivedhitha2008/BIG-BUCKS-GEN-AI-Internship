positive_words = ["good", "great", "excellent", "amazing", "love",
"awesome", "happy", "wonderful", "best", "useful"]
negative_words = ["bad", "poor", "worst", "hate", "disappointed",
"terrible", "awful", "boring", "slow", "useless"]
positive = 0
negative = 0
neutral = 0

n = int(input("Enter the number of comments: "))

print("\nEnter the social media comments:")

for i in range(n):
    comment = input(f"Comment {i + 1}: ").lower()

    pos_count = 0
    neg_count = 0

    words = comment.split()

    for word in words:
        word = word.strip(".,!?;:")
        if word in positive_words:
            pos_count += 1
        elif word in negative_words:
            neg_count += 1

    if pos_count > neg_count:
        sentiment = "Positive"
        positive += 1
    elif neg_count > pos_count:
        sentiment = "Negative"
        negative += 1
    else:
        sentiment = "Neutral"
        neutral += 1

    print("Sentiment:", sentiment)

total = positive + negative + neutral

if total > 0:
    positive_percentage = (positive / total) * 100
else:
    positive_percentage = 0

print("\n----- FINAL SENTIMENT REPORT -----")
print("Total comments     :", total)
print("Positive comments  :", positive)
print("Negative comments  :", negative)
print("Neutral comments   :", neutral)
print("Positive percentage: {:.2f}%".format(positive_percentage))