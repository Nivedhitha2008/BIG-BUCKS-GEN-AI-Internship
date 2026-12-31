# Product Review Sentiment Analyzer

## Aim
An online shopping company receives many customer reviews. This project uses Python and TextBlob to classify them as positive, negative or neutral and count each type.

## Features
- Accepts multiple customer reviews
- Calculates a polarity score for each review
- Classifies each review's sentiment
- Displays a final summary

## Technologies Used
Python 3 and TextBlob

## How It Works
| Polarity score | Sentiment |
|----------------|-----------|
| Greater than 0 | Positive |
| Less than 0 | Negative |
| Equal to 0 | Neutral |

## How to Run
```bash
pip install -r requirements.txt
python review_analyzer.py
```

## Sample Output
```text
======================================
     PRODUCT REVIEW SENTIMENT ANALYZER
======================================
Enter the number of reviews: 3

Review 1 :
Enter your review: The phone is amazing and works perfectly.
Polarity Score: 0.8
Review Type: Positive

Review 2 :
Enter your review: The product is terrible and useless.
Polarity Score: -0.75
Review Type: Negative

Review 3 :
Enter your review: The delivery was completed today.
Polarity Score: 0.0
Review Type: Neutral

========== FINAL REPORT ==========
Number of Reviews: 3
Positive Feedback: 1
Negative Feedback: 1
Neutral Feedback: 1
==================================
```

## Result
The analyzer classifies multiple reviews and summarises the results, helping a company understand customer opinions.