from pypdf import PdfReader


class ResumeParser:
    def __init__(self):
        pass

    def extract_text(self, pdf_file):
        """
        Extract text from uploaded PDF file.

        Args:
            pdf_file: Streamlit UploadedFile object

        Returns:
            str
        """

        if pdf_file is None:
            raise ValueError("No resume uploaded.")

        try:
            reader = PdfReader(pdf_file)

            text = ""

            for page in reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

            text = text.strip()

            if not text:
                raise ValueError("No readable text found in PDF.")

            return text

        except Exception as e:
            raise Exception(f"Unable to read PDF: {e}")