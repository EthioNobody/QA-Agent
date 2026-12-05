import json

from services.ollama_service import ask
from services.file_service import (
    load_prompt,
    load_qa_rules
)
from services.json_service import extract_json


class BaseAgent:

    prompt_file = ""

    def build_prompt(self, **kwargs):

        rules = load_qa_rules()

        prompt = (
            rules
            + "\n\n"
            + load_prompt(
                self.prompt_file
            )
        )

        for key, value in kwargs.items():

            if not isinstance(
                value,
                str
            ):
                value = json.dumps(
                    value,
                    indent=2
                )

            prompt = prompt.replace(
                f"{{{key}}}",
                value
            )

        return prompt

    def invoke(self, **kwargs):

        prompt = self.build_prompt(
            **kwargs
        )

        response = ask(
            prompt
        )

        print("\n=== RAW MODEL RESPONSE ===\n")
        print(response)
        print("\n==========================\n")

        return extract_json(
            response
        )