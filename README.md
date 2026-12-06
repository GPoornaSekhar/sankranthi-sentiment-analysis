# Sankranthi/Pongal 2027 Sentiment Analysis

## Project Overview

This project analyses the cultural, business and harvesting aspects of the upcoming Sankranthi/Pongal 2027 festival across five South Indian states:

- Andhra Pradesh
- Telangana
- Tamil Nadu
- Kerala
- Karnataka

The project uses Python, LangChain and Google's Gemini model to generate a structured research report in JSON format.

## Objectives

- Identify important business regions across the selected states.
- Identify websites that provide relevant agricultural, business and regional information.
- Consolidate cultural, business and harvesting-related findings.
- Organise the results into a structured JSON output.

## Technologies Used

- Python
- LangChain
- Google Gemini API
- JSON
- python-dotenv

## Project Files

| File                        | Description                             |
| --------------------------- | --------------------------------------- |
| `code.py`                   | Main Python program                     |
| `sankranthi_sentiment.json` | Generated research output               |
| `requirements.txt`          | Python dependencies                     |
| `.gitignore`                | Excludes API keys and unnecessary files |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/GPoornaSekhar/sankranthi-sentiment-analysis.git
```

### 2. Open the project folder

```bash
cd sankranthi-sentiment-analysis
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project folder and add:

```text
GOOGLE_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your own API key.

Do not upload the `.env` file to GitHub.

## Run the Project

Run the Python program:

```bash
python code.py
```

The program uses LangChain to send the research prompt to Gemini and generates a structured JSON response.

The output is saved as:

```text
sankranthi_sentiment.json
```

## Output

The JSON output contains information about the five selected states, including cultural traditions, business regions, relevant websites and sentiment-related findings.

## Research Limitations

The current version uses knowledge-based analysis and does not perform live website verification or real-time market data collection.

Therefore, current business conditions, agricultural prices and sentiment should be independently verified using reliable sources.

## Author

GPoornasekhar
