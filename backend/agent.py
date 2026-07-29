import json
import ast_parser
import json_parser      # or swagger_parser if that's your filename
import build_prompt
from llm import generate_readme

class DocumentationAgent:

    def run_from_text(self, code):

        try:
            # Try parsing as JSON (OpenAPI/Swagger)
            json.loads(code)

            metadata = json_parser.parse_openapi_text(code)

        except json.JSONDecodeError:
            # Otherwise parse as Python
            metadata = ast_parser.parse_python_text(code)

        prompt = build_prompt.build_prompt(code, metadata)

        markdown = generate_readme(prompt)

        return markdown