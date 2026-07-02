import pdfplumber


class ResumeParserError(Exception):
    pass


def extract_text_from_pdf(path: str) -> str:
    try:
        with pdfplumber.open(path) as pdf:
            text_pages = [page.extract_text() or "" for page in pdf.pages]
    except Exception as exc:
        raise ResumeParserError("Unable to process the uploaded file. Please upload a valid PDF.") from exc

    text = "\n".join(text_pages).strip()
    if not text:
        raise ResumeParserError("The uploaded PDF does not contain readable text.")

    cleaned_text = " ".join(text.split())
    if not cleaned_text:
        raise ResumeParserError("Unable to extract any text from the resume PDF.")

    return cleaned_text
