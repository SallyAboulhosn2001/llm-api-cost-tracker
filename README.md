# LLM API & Cost Tracker

A Python application that communicates with the Google Gemini API, tracks token consumption, and calculates estimated API costs.

## Features

- Real LLM API integration
- Dynamic user prompts
- Secure API key configuration
- Input validation
- Exception handling
- Token usage tracking
- Estimated cost calculation

## Installation

1. Create and activate a Python virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Create a `.env` file containing your `GEMINI_API_KEY`.
4. Run the application using `python main.py`.

## Technologies

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- Git

## Limitations

- Pricing rates are illustrative and do not represent actual API billing.
- Cost calculations do not account for caching or additional reasoning tokens.
- The application currently uses a terminal-based interface.