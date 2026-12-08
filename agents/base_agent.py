import json

from services.ollama_service import ask

from services.file_service import (
    load_prompt,
    load_qa_rules
)

from services.json_service import (
    extract_json
)


class BaseAgent:

    prompt_file = ""

    def build_prompt(
        self,
        **kwargs
    ):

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

                if hasattr(
                    value,
                    "model_dump"
                ):
                    value = (
                        value.model_dump()
                    )

                value = json.dumps(
                    value,
                    indent=2
                )

            prompt = prompt.replace(
                f"{{{key}}}",
                value
            )

        return prompt

    def invoke(
        self,
        **kwargs
    ):

        prompt = self.build_prompt(
            **kwargs
        )

        response = ask(
            prompt
        )

        print(
            "\n=== RAW MODEL RESPONSE ===\n"
        )

        print(
            response
        )

        print(
            "\n==========================\n"
        )

        try:

            return extract_json(
                response
            )

        except Exception:

            print(
                "\nAttempting JSON repair...\n"
            )

            repair_prompt = f"""
The following JSON is invalid.

Return ONLY valid JSON.

{response}
"""

            fixed = ask(
                repair_prompt
            )

            print(
                "\n=== REPAIRED RESPONSE ===\n"
            )

            print(
                fixed
            )

            print(
                "\n========================\n"
            )

            return extract_json(
                fixed
            )