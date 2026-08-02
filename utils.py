import re


def clean_text(text: str) -> str:
    """
    Remove extra spaces/newlines.
    """

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def validate_resume(text: str):
    if not text:
        raise ValueError("Resume text is empty.")


def validate_jd(jd: str):
    if not jd.strip():
        raise ValueError("Job Description cannot be empty.")