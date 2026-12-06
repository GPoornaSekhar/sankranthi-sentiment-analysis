# Project Workflow

## Project Title

Sankranthi/Pongal 2027 Cultural, Business and Harvesting Sentiment
Analysis

## Project Overview

This project explores cultural traditions, business regions and
harvesting-related information associated with the upcoming
Sankranthi/Pongal festival across five South Indian states: Andhra
Pradesh, Telangana, Tamil Nadu, Kerala and Karnataka.

The Python application uses LangChain and Google's Gemini model to
generate a structured research report in JSON format.

## Workflow

1.  **Define the research topic**\
    The project focuses on festival-related cultural, business and
    harvesting information for the five selected states.

2.  **Prepare the prompt**\
    The Python program prepares instructions for Gemini to identify
    business regions, relevant information websites and state-wise
    findings.

3.  **Send the prompt to Gemini**\
    LangChain sends the prompt to the configured Gemini model using the
    Google Gemini API.

4.  **Receive the model response**\
    The application receives the generated response from Gemini.

5.  **Parse the response**\
    The program extracts the response text and parses it as JSON.

6.  **Validate the data**\
    The application checks the JSON structure and verifies that the
    required states and fields are present.

7.  **Save the output**\
    The final structured report is saved to `sankranthi_sentiment.json`.

## Workflow Diagram

Research Topic\
↓\
Prompt Preparation\
↓\
LangChain + Gemini\
↓\
Generated Research Response\
↓\
JSON Parsing\
↓\
Data Validation\
↓\
Save `sankranthi_sentiment.json`

## Technologies Used

-   Python
-   LangChain
-   Google Gemini API
-   JSON
-   python-dotenv

## Output

The project produces a JSON report containing state-wise cultural
information, business regions, relevant websites and sentiment-related
findings.

## Research Limitations

The current implementation uses knowledge-based generation and does not
perform live website verification or real-time market data collection.
Website details, current business conditions, agricultural prices and
sentiment should be independently verified using reliable sources before
being treated as current findings.

## Security

The Gemini API key is stored in an environment file and should not be
committed to GitHub. The `.gitignore` file excludes environment files
and the Python virtual environment from version control.
