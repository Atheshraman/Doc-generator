from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

def generate_readme(prompt):

    response = llm.invoke(prompt)

    return _strip_code_fence(response.content)


def _strip_code_fence(text):
    """
    Gemini sometimes wraps the whole README in a ```markdown ... ```
    fence. If rendered as-is, the client's markdown renderer treats
    the entire response as one literal code block instead of parsing
    it, so the preview never looks "formatted". Strip an outer fence
    if present.
    """

    stripped = text.strip()

    if stripped.startswith("```"):

        lines = stripped.split("\n")
        lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        stripped = "\n".join(lines).strip()

    return stripped