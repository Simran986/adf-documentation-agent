import ollama
from docx import Document


def generate_documentation(json_data):

    prompt = f"""
You are a Senior Azure Data Engineer and Databricks Architect.

Analyze the following Azure Data Factory (ADF) Pipeline JSON and provide a detailed assessment.

ADF Pipeline JSON:

{json_data}
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def create_doc(content):

    doc = Document()

    doc.add_heading(
        "ADF Pipeline Documentation",
        level=1
    )

    doc.add_paragraph(content)

    file_name = "ADF_Documentation.docx"

    doc.save(file_name)

    return file_name