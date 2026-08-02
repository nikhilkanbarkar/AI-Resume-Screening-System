import re


class JDMatcher:

    def __init__(self):
        pass

    def calculate_match(self, resume_text: str, jd_text: str):

        resume_words = set(
            re.findall(r"[A-Za-z0-9+#.]+", resume_text.lower())
        )

        jd_words = set(
            re.findall(r"[A-Za-z0-9+#.]+", jd_text.lower())
        )

        if len(jd_words) == 0:
            return 0

        matched = resume_words.intersection(jd_words)

        score = (len(matched) / len(jd_words)) * 100

        return round(score, 2)