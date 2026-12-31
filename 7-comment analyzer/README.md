# Social Media Comment Analyzer

## Introduction
A Python program that helps a company understand reactions to a new product announcement. It labels each comment as positive, negative or neutral using keywords.

## Objective
Analyse multiple comments, show each sentiment and report the counts and positive percentage.

## Technologies Used
Python 3 (lists, loops, conditional statements and string handling)

## How It Works
1. Read the number of comments and each comment.
2. Convert each comment to lowercase and remove punctuation around words.
3. Count positive and negative keywords.
4. More positive words means Positive, more negative words means Negative, otherwise Neutral.
5. Display the final report.

**Positive percentage** = (positive comments / total comments) × 100

## How to Run
```bash
python comment_analyzer.py
```

## Sample Output
```text
Enter the number of comments: 5

Enter the social media comments:
Comment 1: This product is amazing and useful
Sentiment: Positive
Comment 2: The product is very bad
Sentiment: Negative
Comment 3: I love the new features
Sentiment: Positive
Comment 4: The announcement was today
Sentiment: Neutral
Comment 5: The app is slow and disappointing
Sentiment: Negative

----- FINAL SENTIMENT REPORT -----
Total comments     : 5
Positive comments  : 2
Negative comments  : 2
Neutral comments   : 1
Positive percentage: 40.00%
```

## Limitations
- Only words in the keyword lists are recognised.
- Negation is not understood, so “not good” is counted as positive.

## Result
The program classifies comments and summarises the overall reaction to the announcement.