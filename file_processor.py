from io import BytesIO
from pypdf import PdfReader


def extract_text(uploaded_file):

    filename = uploaded_file.name.lower()

    # -----------------------------
    # TXT file
    # -----------------------------
    if filename.endswith(".txt"):

        text = uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        )

        return text.strip()

    # -----------------------------
    # PDF file
    # -----------------------------
    if filename.endswith(".pdf"):

        pdf_bytes = BytesIO(
            uploaded_file.getvalue()
        )

        reader = PdfReader(pdf_bytes)

        pages = []

        for page in reader.pages:

            page_text = page.extract_text() or ""

            if page_text.strip():

                pages.append(page_text)

        return "\n\n".join(pages).strip()

    # -----------------------------
    # Unsupported file
    # -----------------------------

    raise ValueError(
        "Only PDF and TXT files are supported."
    )