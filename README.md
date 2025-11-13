# Statistics Quiz Chatbot

A Shiny for Python application that provides an interactive statistics quiz using Google's Gemini AI model.

## Prerequisites

- Python 3.7+
- Google API key (for Gemini)

## Installation

1. Clone or download this repository
2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Setup

1. Create a `.env` file in the project root with your Google API key:
```
GOOGLE_API_KEY=your_google_api_key_here
```

2. Make sure the `.env` file is in the same directory as `main.py`

## Running the Application

Run the application using:
```bash
shiny run main.py
```

The app will start and be available at `http://localhost:8000` by default.

## Features

- Interactive chat interface
- Statistics quiz with three difficulty levels (easy, medium, hard)
- 5 multiple-choice questions per quiz
- Performance summary and feedback
- Hint system available during quiz

## Usage

1. Open the application in your browser
2. Choose a difficulty level when prompted
3. Answer the 5 multiple-choice questions
4. Receive your performance summary and feedback
5. Option to retake the quiz

## Project Structure

```
Shiny/
├── main.py          # Main application file
├── requirements.txt # Python dependencies
├── .env             # Environment variables (API key)
├── .gitignore       # Git ignore file
└── README.md        # This file
```