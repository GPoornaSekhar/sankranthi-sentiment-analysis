
import os
import json
import re
from datetime import date
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


# ============================================================
# Sankranthi / Pongal 2027 Research Project
# LangChain + Gemini 3.8 Flash
#
# Output: sankranthi_sentiment.json
# ============================================================

# 1. Project settings

PROJECT_NAME = (
    "Sankranthi/Pongal 2027 Cultural, "
    "Business and Harvesting Sentiment Analysis"
)

MODEL_NAME = "gemini-3.8-flash"

OUTPUT_FILE = Path("sankranthi_sentiment.json")

STATES = [
    "Andhra Pradesh",
    "Telangana",
    "Tamil Nadu",
    "Kerala",
    "Karnataka"
]

# 2. Festival dates

FESTIVAL_DATES = {
    "Andhra Pradesh": {
        "Bhogi": "2027-01-14",
        "Makara Sankranti": "2027-01-15",
        "Kanuma": "2027-01-16",
        "Festival_name": "Sankranthi"
    },

    "Telangana": {
        "Bhogi": "2027-01-14",
        "Makara Sankranti": "2027-01-15",
        "Kanuma": "2027-01-16",
        "Festival_name": "Sankranthi"
    },

    "Tamil Nadu": {
        "Bhogi": "2027-01-14",
        "Thai Pongal": "2027-01-15",
        "Mattu Pongal": "2027-01-16",
        "Kaanum Pongal": "2027-01-17",
        "Festival_name": "Pongal"
    },

    "Kerala": {
        "Makara Sankranti": "2027-01-15",
        "Makaravilakku": (
            "Confirm the official 2027 Sabarimala schedule"
        ),
        "Festival_name": "Makara Sankranti / Makaravilakku"
    },

    "Karnataka": {
        "Makara Sankranti": "2027-01-15",
        "Festival_name": "Makara Sankranti / Suggi"
    }
}

# 3. Relevant websites

SOURCE_WEBSITES = [
    {
        "website_name": "AGMARKNET",
        "url": "https://agmarknet.gov.in/",
        "purpose": (
            "Agricultural commodity arrivals and mandi prices"
        )
    },
    {
        "website_name": "e-NAM",
        "url": "https://enam.gov.in/web/",
        "purpose": (
            "Agricultural market information and trading"
        )
    },
    {
        "website_name": "APEDA",
        "url": "https://apeda.gov.in/",
        "purpose": (
            "Agricultural and food product export information"
        )
    },
    {
        "website_name": "Government of India Utsav",
        "url": "https://utsav.gov.in/",
        "purpose": (
            "Festival information and cultural background"
        )
    },
    {
        "website_name": "Incredible India",
        "url": "https://www.incredibleindia.gov.in/",
        "purpose": (
            "Indian cultural and tourism information"
        )
    },
    {
        "website_name": "Tamil Nadu Agricultural Marketing",
        "url": "https://www.agrimark.tn.gov.in/",
        "purpose": (
            "Tamil Nadu agricultural marketing information"
        )
    },
    {
        "website_name": "Kerala Department of Economics and Statistics",
        "url": "https://ecostat.kerala.gov.in/",
        "purpose": (
            "Kerala statistics and market price information"
        )
    }
]

# 4. Load API key

load_dotenv(".env")
load_dotenv("poorna.env")

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError(
        "Google API key not found. "
        "Add GOOGLE_API_KEY to your .env or poorna.env file."
    )

# 5. Initialize Gemini

llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=api_key,
    max_retries=2
)

# 6. Prepare prompt data

research_date = date.today().isoformat()

festival_dates_json = json.dumps(
    FESTIVAL_DATES,
    ensure_ascii=False,
    indent=4
)

source_websites_json = json.dumps(
    SOURCE_WEBSITES,
    ensure_ascii=False,
    indent=4
)

# 7. Research prompt

prompt = """
You are a cultural, agricultural, and business research
assistant.

PROJECT:
Sankranthi/Pongal 2027 Cultural, Business and Harvesting
Sentiment Analysis.

RESEARCH DATE:
""" + research_date + """

FESTIVAL YEAR:
2027

STATES:
Andhra Pradesh, Telangana, Tamil Nadu, Kerala, Karnataka.

FESTIVAL DATE REFERENCE:
""" + festival_dates_json + """

POSSIBLE REFERENCE WEBSITES:
""" + source_websites_json + """

RESEARCH LIMITATIONS:

This program does not provide live web browsing.

Do not claim that you opened, searched, checked, or verified
any website during this task.

Use your general knowledge for established cultural
information. Clearly mark information that requires
live verification.

Do not invent:
- Current market prices
- 2027 crop production figures
- 2027 crop arrival figures
- Business revenue or sales figures
- Festival shopping statistics
- Surveys or customer opinions
- News reports
- Website findings
- Official schedules that have not been verified

The festival is upcoming in January 2027.

Analyse preparations and expectations for the upcoming
festival only. Do not report the 2027 festival as if it
has already happened.

TASK 1: FESTIVAL EXPLANATION FOR EACH STATE

For each of the five states, explain the festival in detail.

Include:
1. Festival name and regional names
2. Meaning and cultural background
3. Religious or seasonal significance
4. Historical or traditional background, where known
5. Main festival days and their meanings
6. Traditional rituals and customs
7. Decorations and household preparations
8. Traditional foods and sweets
9. Traditional clothing, where relevant
10. Folk arts, music, dance, and cultural performances
11. Community activities and family gatherings
12. Agricultural and harvesting connection
13. Regional differences within the state

Write a state-wise summary of approximately 150 to 250 words.

Do not assume all five states celebrate the festival
in exactly the same way.

CULTURAL ACCURACY GUIDANCE:

Andhra Pradesh:
Discuss Bhogi, Sankranthi, and Kanuma.
Relevant customs may include muggulu, gobbemmalu,
Haridasu, Gangireddu, cattle-related traditions,
harvest celebrations, family gatherings, and regional foods.
Describe these as regional customs where appropriate.

Telangana:
Discuss Bhogi and Sankranthi traditions, muggulu,
gobbemmalu, family celebrations, kite flying in some areas,
and regional folk customs.
Do not claim every custom is practised throughout the state.

Tamil Nadu:
Discuss the Pongal festival sequence:
Bhogi, Thai Pongal, Mattu Pongal, and Kaanum Pongal.
Explain the preparation of Pongal, the expression
"Pongalo Pongal", kolam, sugarcane, cattle traditions,
gratitude to the Sun and nature, and family or community
celebrations.

Kerala:
Explain Makara Sankranti and the Sabarimala pilgrimage
connection, including Makaravilakku traditions where
appropriate.
Do not incorrectly describe Kerala as following the same
four-day Pongal sequence as Tamil Nadu.
Do not claim Makara Sankranti is Kerala's main harvest
festival. Explain that Onam is strongly associated with
Kerala's major harvest festival traditions.

Karnataka:
Discuss Makara Sankranti and Suggi traditions.
Explain Ellu-Bella exchange, sesame, jaggery, sugarcane,
cattle-related customs, and regional celebrations where
appropriate.
Do not claim every custom is practised throughout the state.

TASK 2: BUSINESS AND AGRICULTURAL REGIONS

Identify important business and agricultural regions in
each state that may be relevant to Sankranthi/Pongal
preparations.

For each region provide:
- Region or city name
- State
- Business or agricultural importance
- Relevant crops, markets, or industries
- Possible connection to festival preparations
- Whether the connection is established or a potential
  connection

Consider, where relevant:

Andhra Pradesh:
Krishna and Godavari deltas, Guntur, Vijayawada,
Visakhapatnam, and other suitable regions.

Telangana:
Hyderabad, Nizamabad, Karimnagar, Warangal, Khammam,
and other suitable regions.

Tamil Nadu:
Cauvery delta, Thanjavur, Tiruvarur, Nagapattinam,
and other suitable regions.

Kerala:
Relevant agricultural, retail, tourism, and pilgrimage
regions. Include Pathanamthitta/Sabarimala in the
pilgrimage context where appropriate.

Karnataka:
Mandya, Mysuru, Belagavi, and suitable North Karnataka
regions.

These are examples, not a mandatory list.
Choose regions based on their actual relevance.

Do not claim a region has increased festival sales
unless supported by current evidence.

TASK 3: WEBSITES FOR BUSINESS AND AGRICULTURAL SENTIMENT

Identify useful websites for researching the regions.

For each website provide:
- Website name
- URL
- Information it may provide
- Which state or region it may help analyse
- Type of evidence available
- Whether the website was actually checked

Possible sources include:
AGMARKNET, e-NAM, APEDA, state agricultural marketing
departments, state economics and statistics departments,
official tourism websites, and official festival sources.

Do not state that a website provides festival sentiment
unless it actually publishes sentiment data.

Explain that agricultural prices, market arrivals,
tourism information, news, and consumer sentiment are
different types of evidence.

TASK 4: UPCOMING 2027 SENTIMENT

Analyse the upcoming 2027 festival only.

For each state provide:
- Cultural sentiment outlook
- Agricultural/harvest outlook
- Business sentiment outlook
- Potential business sectors that may be affected
- Evidence available
- Evidence missing
- Sentiment label
- Confidence level

Use these sentiment labels:
"Positive"
"Neutral"
"Negative"
"Mixed"
"Insufficient Data"

IMPORTANT:
Cultural enthusiasm based on established traditions may
be described as a cultural outlook.

Do not convert cultural traditions into measured
consumer sentiment.

For business and agricultural sentiment, use
"Insufficient Data" unless reliable current evidence
supports another label.

Do not forecast sales, crop yields, market prices,
or economic growth without evidence.

TASK 5: CONSOLIDATED COMPARISON

Compare all five states.

Include:
- Similar cultural themes
- Important differences
- Harvest and agricultural connections
- Business sectors that may be relevant
- Differences in available evidence
- Established facts
- Cautious interpretations
- Conclusions that cannot currently be made

TASK 6: JSON OUTPUT

Return ONLY one valid JSON object.

Do not include:
- Markdown code fences
- Explanatory text outside JSON
- Comments inside JSON
- Trailing commas
- Invalid quotation marks

Use this structure:

{
    "project": "Sankranthi/Pongal 2027 Cultural, Business and Harvesting Sentiment Analysis",
    "model": "gemini-3.8-flash",
    "research_date": "YYYY-MM-DD",
    "festival_year": 2027,
    "research_method": {
        "method": "Knowledge-based analysis without live web search",
        "live_web_search_performed": false,
        "current_data_verified": false
    },
    "states": [
        {
            "state": "Andhra Pradesh",
            "festival_name": "",
            "festival_dates": {},
            "festival_explanation": "",
            "traditions_and_rituals": [],
            "decorations": [],
            "traditional_foods": [],
            "traditional_arts_and_activities": [],
            "agricultural_significance": "",
            "important_business_regions": [],
            "important_agricultural_regions": [],
            "relevant_business_sectors": [],
            "relevant_websites": [],
            "sentiment_analysis": {
                "cultural_sentiment": "",
                "agricultural_sentiment": "",
                "business_sentiment": "",
                "overall_sentiment": "Insufficient Data",
                "evidence": [],
                "limitations": [],
                "confidence": "Low"
            },
            "state_summary": ""
        }
    ],
    "consolidated_comparison": {
        "similarities": [],
        "differences": [],
        "agricultural_comparison": "",
        "business_comparison": "",
        "sentiment_comparison": "",
        "data_gaps": []
    },
    "overall_conclusion": "",
    "limitations": []
}

The "states" array must contain exactly these five states:
Andhra Pradesh, Telangana, Tamil Nadu, Kerala, Karnataka.

Use exactly the JSON keys shown above.
All keys must begin and end with double quotation marks.

The output must be valid JSON that can be parsed by Python's
json.loads().

Use concise but meaningful details.
Do not repeat the same information unnecessarily.
"""

# 8. Call Gemini

def run_research():
    try:
        print("Starting Sankranthi/Pongal 2027 research...")
        print("Using model:", MODEL_NAME)

        response = llm.invoke(prompt)

        response_text = response.content

        # Gemini may return a list of text blocks.
        if isinstance(response_text, list):
            text_parts = []

            for item in response_text:
                if isinstance(item, dict) and "text" in item:
                    text_parts.append(item["text"])

                elif isinstance(item, str):
                    text_parts.append(item)

            response_text = "\n".join(text_parts)

        if not isinstance(response_text, str):
            raise TypeError(
                "Gemini returned an unexpected response format."
            )

        return response_text

    except Exception as error:
        error_message = str(error)

        if (
            "429" in error_message
            or "RESOURCE_EXHAUSTED" in error_message
        ):
            raise RuntimeError(
                "Gemini API quota exceeded. "
                "Wait for your quota to reset or check "
                "Google AI Studio rate limits."
            ) from error

        raise RuntimeError(
            f"Gemini prompt execution failed: {error}"
        ) from error

# 9. Clean and parse JSON response

def parse_json_response(response_text):
    cleaned_text = response_text.strip()

    # Remove Markdown code fences if Gemini adds them.
    cleaned_text = re.sub(
        r"^```(?:json)?\s*",
        "",
        cleaned_text,
        flags=re.IGNORECASE
    )

    cleaned_text = re.sub(
        r"\s*```$",
        "",
        cleaned_text
    )

    try:
        data = json.loads(cleaned_text)

    except json.JSONDecodeError as error:
        raise ValueError(
            "Gemini response was not valid JSON. "
            "Try running the program again."
        ) from error

    if not isinstance(data, dict):
        raise ValueError(
            "The JSON response must be an object."
        )

    return data

# 10. Validate JSON structure

def validate_data(data):
    required_keys = [
        "project",
        "model",
        "research_date",
        "festival_year",
        "research_method",
        "states",
        "consolidated_comparison",
        "overall_conclusion",
        "limitations"
    ]

    for key in required_keys:
        if key not in data:
            raise ValueError(
                f"Required JSON key is missing: {key}"
            )

    if not isinstance(data["states"], list):
        raise ValueError(
            "The states field must be a list."
        )

    returned_states = [
        state.get("state")
        for state in data["states"]
        if isinstance(state, dict)
    ]

    for state_name in STATES:
        if state_name not in returned_states:
            raise ValueError(
                f"State missing from response: {state_name}"
            )

    if len(data["states"]) != 5:
        raise ValueError(
            "The response must contain exactly five states."
        )

# 11. Save JSON output

def save_json(data):
    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            data,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("\nResearch completed successfully.")
    print("JSON file saved to:")
    print(OUTPUT_FILE.resolve())

# 12. Main program

def main():
    response_text = run_research()

    data = parse_json_response(response_text)

    validate_data(data)

    save_json(data)


if __name__ == "__main__":
    main()
