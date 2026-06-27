import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Please set GEMINI_API_KEY in your .env file.")

client = genai.Client(api_key=API_KEY)

PROMPT_FILE = "prompts/structural_review.md"
INPUT_DIR = "input"
OUTPUT_FILE = "output/review_report.md"

def load_instructions():
    with open(PROMPT_FILE, "r", encoding="utf-8") as f:
        return f.read()

def upload_files():
    uploaded_files = []
    supported_extensions = {
        ".pdf",
        ".png",
        ".jpg",
        ".jpeg",
        ".webp"
    }

    input_path = Path(INPUT_DIR)
    if not input_path.exists():
        input_path.mkdir(exist_ok=True)
        return []

    for file_path in input_path.iterdir():
        if file_path.suffix.lower() not in supported_extensions:
            continue

        print(f"Uploading: {file_path.name}")
        uploaded = client.files.upload(
            file=str(file_path)
        )
        uploaded_files.append(uploaded)

    return uploaded_files

def generate_report():
    instructions = load_instructions()
    uploaded_files = upload_files()

    if not uploaded_files:
        raise Exception("No input files found. Please place structural drawings/documents in the 'input' directory.")

    contents = []
    for uploaded in uploaded_files:
        contents.append(uploaded)

    contents.append(
        """
Please review all uploaded drawings and documents.

Generate a complete report in Markdown format in Arabic (اللغة العربية).

Requirements:

* Follow the attached review instructions exactly.
* Write the entire output report in Arabic.
* Translate all headings, descriptions, tables, and classifications to Arabic (e.g., Severity Levels: Critical -> حرج, Medium -> متوسط, Minor -> بسيط).
* Cross-check findings across all files.
* Do not invent missing data.
* Clearly identify assumptions.
* Include executive summary in Arabic.
* Include the final disclaimer translated into Arabic.
"""
    )

    print("Generating report using gemini-2.5-pro...")
    response = client.models.generate_content(
        model="gemini-2.5-pro",
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=instructions,
            temperature=0.1,
            top_p=0.8,
            max_output_tokens=32000
        )
    )

    Path("output").mkdir(exist_ok=True)

    # Save the markdown report
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(response.text)
    print(f"Report saved to: {OUTPUT_FILE}")

    # Generate HTML report
    try:
        import markdown
        # Convert Markdown to HTML (enabling tables and fenced code blocks extensions)
        html_content = markdown.markdown(
            response.text, 
            extensions=['tables', 'fenced_code']
        )
        
        # Wrap in a beautiful layout with CSS print support and Arabic fonts
        html_template = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>تقرير مراجعة المخططات الإنشائية</title>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
        body {{
            font-family: 'Cairo', 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 40px auto;
            max-width: 900px;
            line-height: 1.8;
            color: #2d3748;
            padding: 20px;
            background-color: #f7fafc;
        }}
        .report-container {{
            background: #ffffff;
            padding: 40px;
            border-radius: 8px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            border: 1px solid #e2e8f0;
        }}
        h1, h2, h3, h4 {{
            color: #1a365d;
            font-weight: 700;
            margin-top: 1.5em;
            margin-bottom: 0.5em;
        }}
        h1 {{
            font-size: 2.2rem;
            border-bottom: 3px solid #3182ce;
            padding-bottom: 12px;
            text-align: center;
            margin-top: 0;
        }}
        h2 {{
            font-size: 1.6rem;
            border-bottom: 2px solid #edf2f7;
            padding-bottom: 8px;
        }}
        h3 {{
            font-size: 1.3rem;
            color: #2b6cb0;
        }}
        p, li {{
            font-size: 1.05rem;
        }}
        ul, ol {{
            padding-right: 25px;
            padding-left: 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 25px 0;
            font-size: 0.95rem;
        }}
        th, td {{
            border: 1px solid #cbd5e0;
            padding: 12px 15px;
            text-align: right;
        }}
        th {{
            background-color: #ebf8ff;
            color: #2b6cb0;
            font-weight: 700;
        }}
        tr:nth-child(even) {{
            background-color: #f8fafc;
        }}
        hr {{
            border: 0;
            height: 1px;
            background: #e2e8f0;
            margin: 30px 0;
        }}
        blockquote {{
            margin: 20px 0;
            padding: 15px 20px;
            background-color: #ebf8ff;
            border-right: 5px solid #3182ce;
            border-left: none;
            color: #2d3748;
            font-style: italic;
        }}
        @media print {{
            body {{
                background-color: #fff;
                margin: 0;
                padding: 0;
            }}
            .report-container {{
                box-shadow: none;
                border: none;
                padding: 0;
            }}
            table {{
                page-break-inside: avoid;
            }}
            tr {{
                page-break-inside: avoid;
                page-break-after: auto;
            }}
        }}
    </style>
</head>
<body>
    <div class="report-container">
        {html_content}
    </div>
</body>
</html>"""
        
        html_file_path = Path("output/review_report.html")
        with open(html_file_path, "w", encoding="utf-8") as f:
            f.write(html_template)
        print(f"HTML report saved to: {html_file_path}")

        # Attempt to compile to PDF using WeasyPrint (optional step)
        try:
            import weasyprint
            pdf_file_path = Path("output/review_report.pdf")
            print("Compiling HTML to PDF using WeasyPrint...")
            weasyprint.HTML(str(html_file_path)).write_pdf(str(pdf_file_path))
            print(f"PDF report successfully saved to: {pdf_file_path}")
        except ImportError:
            print("\n💡 Tip: To automatically generate PDF reports in the future, install WeasyPrint:")
            print("   .venv/bin/pip install weasyprint")
            print("   (Or simply open output/review_report.html in a web browser and Print/Save as PDF.)\n")
    except Exception as e:
        print(f"Failed to generate HTML/PDF report: {e}")

if __name__ == "__main__":
    generate_report()
