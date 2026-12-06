
from pathlib import Path
import json
from extractor import extract_document

INPUT_DIR = Path("inputs")
OUTPUT_DIR = Path("outputs")


def read_document(filename):
    file_path = INPUT_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return file_path.read_text(encoding="utf-8")


def save_result(result, document_type):
    OUTPUT_DIR.mkdir(exist_ok=True)

    output_file = OUTPUT_DIR / f"{document_type}_result.json"

    output_file.write_text(
        result.model_dump_json(indent=4),
        encoding="utf-8"
    )

    return output_file


def main():
    print("\n===================================")
    print(" AI RESUME AND INVOICE EXTRACTOR")
    print("===================================")

    print("1. Extract Resume Information")
    print("2. Extract Invoice Information")

    choice = input("\nEnter your choice (1 or 2): ").strip()

    if choice == "1":
        document_type = "resume"
        filename = "sample_resume.txt"

    elif choice == "2":
        document_type = "invoice"
        filename = "sample_invoice.txt"

    else:
        print("Invalid choice. Please select 1 or 2.")
        return

    try:
        document_text = read_document(filename)

        print("\nProcessing document with Gemini AI...")

        result = extract_document(document_type, document_text)

        print("\nExtracted Information:")
        print(json.dumps(
            result.model_dump(mode="json"),
            indent=4
        ))

        output_file = save_result(result, document_type)

        print(f"\nJSON successfully saved to: {output_file}")

    except Exception as error:
        print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()
