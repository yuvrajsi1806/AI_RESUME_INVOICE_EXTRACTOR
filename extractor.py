
import os

from dotenv import load_dotenv
from google import genai
from pydantic import ValidationError

from schemas import ResumeData, InvoiceData
from prompts import get_prompt


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL")


# Check API configuration
if not API_KEY:
    raise ValueError("Gemini API key is missing in .env")

if not MODEL_NAME:
    raise ValueError("Gemini model name is missing in .env")


# Initialize Gemini
client = genai.Client(api_key=API_KEY)


def extract_document(document_type, document_text):

    if not document_text.strip():
        raise ValueError("Document text cannot be empty")

    # Select Pydantic schema
    if document_type == "resume":
        schema = ResumeData

    elif document_type == "invoice":
        schema = InvoiceData

    else:
        raise ValueError("Unsupported document type")

    # Generate prompt
    prompt = get_prompt(document_type, document_text)

    try:

        # Send request to Gemini
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": schema
            }
        )

        if not response.text:
            raise ValueError("Empty response from Gemini")

        # Validate JSON using Pydantic
        result = schema.model_validate_json(response.text)

        return result

    except ValidationError as error:
        raise ValueError(
            f"JSON validation failed: {error}"
        ) from error

    except Exception as error:
        raise RuntimeError(
            f"Gemini extraction failed: {error}"
        ) from error
