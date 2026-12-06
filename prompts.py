
RESUME_PROMPT = """
You are a professional resume information extraction system.

Extract the following information:
- name
- email
- phone
- skills
- education
- experience

Rules:
1. Extract only information present in the resume.
2. Never invent missing information.
3. Use null for missing optional fields.
4. Return skills, education and experience as lists.
5. Do not provide explanations outside the JSON.

Example input:
Name: Amit Verma
Email: amit@example.com
Skills: Python, SQL

Example output:
{
  "name": "Amit Verma",
  "email": "amit@example.com",
  "phone": null,
  "skills": ["Python", "SQL"],
  "education": [],
  "experience": []
}

Resume:
{document_text}
"""


INVOICE_PROMPT = """
You are a professional invoice information extraction system.

Extract:
- invoice_number
- invoice_date
- vendor_name
- customer_name
- currency
- subtotal
- tax
- total
- line_items

Rules:
1. Extract only information present.
2. Never invent missing values.
3. Use null for missing optional fields.
4. Return monetary amounts as numbers.
5. Return line_items as a list.
6. Do not calculate missing amounts.

Invoice:
{document_text}
"""


def get_prompt(document_type, document_text):

    if document_type == "resume":
        template = RESUME_PROMPT

    elif document_type == "invoice":
        template = INVOICE_PROMPT

    else:
        raise ValueError("Unsupported document type")

    return template.replace(
        "{document_text}",
        document_text
    )
