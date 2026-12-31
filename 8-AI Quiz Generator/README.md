# AI Quiz Generator

An internship project that generates multiple-choice quizzes with Google's Gemini AI, built in Google Colab.

## Project Introduction

The AI Quiz Generator helps users improve their skills. It uses Gemini AI to generate a quiz on a chosen topic and difficulty level. After answering, users can check their score and understand their mistakes. Pandas is used to organise and display the performance report.

## Problem Statement

To develop an AI Quiz Generator that creates MCQs based on the user's chosen topic, number of questions and difficulty level. The system generates four options, a correct answer and an explanation for each question using Generative AI. It also evaluates the user's responses, calculates the score and displays a performance report.

## Problem Objectives

- Integrate Generative AI into a Python program
- Create effective prompts to generate quiz questions
- Collect and validate user inputs
- Generate structured quiz data using Gemini AI
- Work with lists, dictionaries, conditions and loops
- Evaluate answers and calculate scores
- Generate a performance report using Pandas

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Google Colab | Development platform |
| Gemini API (`gemini-3.5-flash-lite`) | Generates the questions |
| `google-genai` | Creates the Gemini client |
| `requests` | Sends the question generation requests |
| Prompt Engineering | Controls the content and format of questions |
| JSON | Structures and validates AI responses |
| Pandas | Builds the performance report |

## System Workflow

1. Install and import libraries
2. Configure the Gemini API
3. Get and validate user inputs
4. Build the AI prompt
5. Generate and validate quiz questions
6. Display the quiz
7. Collect user answers
8. Check answers and show explanations
9. Calculate the score
10. Generate the Pandas report
11. Display the final summary

## Implementation Details

### 1. Library Installation and Import
`google-genai` and `pandas` are installed. The notebook imports `json`, `time`, `requests`, `pandas`, `genai` and Colab's `userdata`.

### 2. Gemini API Configuration
The API key is read from Google Colab Secrets using `userdata.get("GEMINI_API_KEY")`, and a Gemini client is created. The program stops with a helpful message if the key cannot be loaded.

### 3. User Input
`get_topic()`, `get_question_count()` and `get_difficulty()` collect and validate the topic (2 to 100 characters, with letters), the number of questions (1 to 20) and the difficulty (Easy, Medium or Hard).

### 4. Prompt Engineering
`build_prompt()` gives Gemini a teacher role, the difficulty meanings and clear rules: four options, one correct answer, a short explanation and JSON output.

### 5. Question Generation and Validation
`generate_quiz()` sends the prompt to the Gemini REST API using `requests`. `parse_questions()` and `validate_question()` check the JSON structure, options, answer letter and explanation. Invalid and duplicate questions are removed. The program makes up to 4 attempts to collect the required number of questions.

### 6. Quiz Display and Answer Collection
`display_quiz()` shows the questions without answers. `collect_answers()` accepts only A, B, C or D.

### 7. Answer Evaluation and Score Calculation
`evaluate_answers()` compares each answer with the correct one and records the explanation. `calculate_score()` counts correct and incorrect answers and finds the percentage.

### 8. Performance Report
The results are placed in a Pandas DataFrame. `performance_message()` rates the score:

| Percentage | Performance |
|---|---|
| 80 and above | Excellent |
| 60 to below 80 | Good |
| 40 to below 60 | Fair |
| Below 40 | Needs more practice |

## Screenshots

### User Inputs
![User inputs](Screenshots/image1.png)

### Generated Quiz
![Generated quiz](Screenshots/image2.png)

### Answering the Quiz
![Answering the quiz](Screenshots/image3.png)

### Answer Evaluation
![Answer evaluation](Screenshots/image4.png)

### Performance Report
![Pandas performance report](Screenshots/image5.png)

### Final Summary
![Final summary](Screenshots/image6.png)

## Sample Input and Output

**Input**

```text
Enter the quiz topic: python programming
Number of questions (1-20): 15
Difficulty (Easy / Medium / Hard): easy
```

**Output**

```text
===== FINAL SUMMARY =====
Topic            : python programming
Difficulty       : Easy
Total questions  : 15
Correct answers  : 12
Incorrect answers: 3
Percentage       : 80.0%
Performance      : Excellent
```

## Challenges Faced

- **API integration:** connecting Gemini with Colab and keeping the key secure
- **JSON handling:** making sure responses follow the required format
- **Fewer questions:** retrying until the requested number is collected
- **Duplicate questions:** filtering out repeated questions
- **Input validation:** handling invalid topics, counts, levels and answers
- **API errors:** waiting and retrying when requests fail temporarily
- **Answer accuracy:** validation checks the format, not the facts. In the sample run, Question 6 had two correct options

## Conclusion

The AI Quiz Generator creates MCQs based on the user's topic, number of questions and difficulty level. It checks the answers, calculates the score and displays a performance report using Pandas. This project improved our practical knowledge of Python, Generative AI, API integration and prompt engineering.

## How to Run the Project in Google Colab

1. Open [Google Colab](https://colab.research.google.com).
2. Choose **File → Upload notebook** and select `AI_Quiz_Generator.ipynb`.
3. Set up the API key as described below.
4. Choose **Runtime → Run all**.
5. Enter the topic, number of questions and difficulty when asked.
6. Answer each question to see your results.

## API Key Setup Instructions

1. Create a Gemini API key in [Google AI Studio](https://aistudio.google.com).
2. In Colab, click the **key icon** (Secrets) in the left sidebar.
3. Add a secret named `GEMINI_API_KEY` and paste your key as its value.
4. Turn on **Notebook access**.

Never type your API key directly in the notebook or upload it to GitHub.