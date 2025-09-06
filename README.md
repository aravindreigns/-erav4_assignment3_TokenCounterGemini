# Token Counter

A simple web application built with Python and Flask that counts the number of tokens in a given text.

## Description

This application provides a user-friendly interface to input any text and calculate the number of tokens based on a simple, space-separated word count. It's designed as a beginner-friendly project to demonstrate the fundamentals of web development with Flask.

## Features

-   Simple and clean user interface.
-   Text area for user input.
-   Real-time token calculation.
-   Clear explanation of the tokenization logic used.

## Tokenizer Logic

The tokenization logic for this application is straightforward:
-   The input text is split by spaces.
-   Multiple spaces between words are treated as a single separator.
-   The total count of the resulting words is the "token count".

## Technologies Used

-   **Backend:** Python, Flask
-   **Frontend:** HTML, CSS
-   **Package Manager:** uv

## Local Setup and Installation

To run this application on your local machine, please follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YOUR_USERNAME/TokenCounterGemini.git
    cd TokenCounterGemini
    ```

2.  **Create and activate a virtual environment using uv:**
    ```bash
    uv venv
    ```
    -   On Windows (PowerShell):
        ```powershell
        .venv\Scripts\Activate.ps1
        ```
    -   On macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```

3.  **Install the required dependencies:**
    ```bash
    uv pip install -r requirements.txt
    ```

4.  **Run the application:**
    ```bash
    python app.py
    ```

5.  Open your web browser and navigate to `http://127.0.0.1:5000`.

## Usage

1.  Enter the text you want to analyze in the text box.
2.  Click the "Count Tokens" button.
3.  The application will display the total token count below the form.
