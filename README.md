
# AI Resume and Invoice Extractor

An AI-powered document extraction application built using Python, Google Gemini API, and Pydantic.

## Features

- Extract structured information from resumes.
- Extract structured information from invoices.
- Uses Gemini AI for document understanding.
- Uses Pydantic for JSON data validation.
- Saves extracted information as JSON files.
- Supports parameterized prompt templates.
- Includes few-shot prompting examples.

## Technologies Used

- Python 3.10
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- Python-dotenv

## Project Structure

```text
Task1_LLM_Document_Extractor/
├── inputs/
│   ├── sample_resume.txt
│   └── sample_invoice.txt
├── outputs/
├── main.py
├── schemas.py
├── prompts.py
├── extractor.py
├── test_schemas.py
├── test_gemini.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

1. Clone this repository.

2. Create a virtual environment:

   python -m venv venv

3. Activate the environment:

   Windows PowerShell:
   .\venv\Scripts\Activate.ps1

4. Install dependencies:

   pip install -r requirements.txt

5. Create a `.env` file using `.env.example`.

6. Add your Gemini API key and model name to `.env`.

## Run the Application

python main.py

Select:

1. Resume extraction
2. Invoice extraction

The extracted JSON files are saved in the outputs folder.

## Run Tests

python -m unittest test_schemas.py

## Security

Never upload your actual Gemini API key or `.env` file to GitHub.

## Author

Yuvraj Singh Rajpurohit
