# PyTrainer — Interactive Python Learning App

## Authors

This project was developed collaboratively by [ngkomm](https://github.com/ngkomm) and [meenal-ap](https://github.com/meenal-ap) as part of the RediSchool Python course.

## 1. Project Overview

**PyTrainer** is a text-based application designed to help beginners learn and practise Python. It provides interactive exercises, automatic answer checking and a simple way to track learning progress.

## 2. Main Features

Users select a difficulty level: Beginner or Intermediate. They can also choose a specific topic or select **All Topics**, allowing the application to randomly choose an available topic for the selected level.

Each training session consists of four questions:
- 3 Quiz questions with multiple-choice answers;
- 1 Practice question requiring a short written answer.

After each answer, the application provides feedback and an explanation. At the end of the session, the final score is calculated and saved in the results history. Users can also view their previous results.

## 3. Project Structure

The application follows a modular structure, with each Python file responsible for a specific task:

- **main.py** — displays the main menu and starts the application.
- **trainer.py** — manages the training process, including topic and level selection and question flow.
- **data_manager.py** — loads, validates and filters question data.
- **answer_checker.py** — checks the user's answers.
- **results.py** — calculates and formats results and manages training history.
- **question_analysis.py** — provides additional functions for analysing questions by topic, difficulty level and question type.

## 4. Technical Implementation

The application is developed in Python. Questions and training history are stored in JSON files.

The project uses a modular design with clearly separated responsibilities. For example, the `results.py` module uses separate functions to count correct answers, calculate percentages and format the final score.

This approach improves code readability, makes individual components easier to test and supports future development.

Individual functions and modules were tested using separate test files, followed by integration testing of the complete application.