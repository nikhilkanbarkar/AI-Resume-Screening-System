import os

from dotenv import load_dotenv

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from prompts import SYSTEM_PROMPT

load_dotenv()


class LLMService:

    def __init__(self):

        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env")

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash",   # or gemini-2.5-pro
            google_api_key=api_key,
            temperature=0.3,
        )

    def analyze_resume(self, resume_text: str, job_description: str):

        messages = [

            SystemMessage(content=SYSTEM_PROMPT),

            HumanMessage(
                content=f"""
Analyze the following Resume against the Job Description.

Return ONLY valid JSON.

Resume:
------------------------
{resume_text}

Job Description:
------------------------
{job_description}
"""
            )
        ]

        try:

            response = self.llm.invoke(messages)

            content = response.content

            # If Gemini returns plain string
            if isinstance(content, str):
                return content

            # If Gemini returns list of content blocks
            elif isinstance(content, list):

                final_text = ""

                for item in content:

                    # AIMessage content block
                    if hasattr(item, "text"):
                        final_text += item.text

                    # Dictionary block
                    elif isinstance(item, dict):
                        final_text += item.get("text", "")

                    # Fallback
                    else:
                        final_text += str(item)

                return final_text

            else:
                return str(content)

        except Exception as e:
            raise Exception(f"LLM Error: {e}")