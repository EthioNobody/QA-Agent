import json

from services.ollama_service import (
    ask
)

from services.file_service import (
    load_prompt,
    load_qa_rules
)

from services.json_service import (
    extract_json
)


class BaseAgent:

    prompt_file = ""

    def __init__(
        self,
        prompt_file: str = ""
    ):

        if prompt_file:

            self.prompt_file = (
                prompt_file
            )

    #
    # Prompt Construction
    #

    def build_prompt(
        self,
        **kwargs
    ):

        rules = (
            load_qa_rules()
        )

        prompt_template = (
            load_prompt(
                self.prompt_file
            )
        )

        prompt = (

            rules

            + "\n\n"

            + prompt_template

        )

        for key, value in kwargs.items():

            #
            # Pydantic model
            #

            if hasattr(
                value,
                "model_dump"
            ):

                value = (
                    value
                    .model_dump()
                )

            #
            # Serialize
            #

            if not isinstance(
                value,
                str
            ):

                value = json.dumps(

                    value,

                    indent=2,

                    ensure_ascii=False

                )

            prompt = prompt.replace(

                f"{{{key}}}",

                value

            )

        return prompt

    #
    # Raw LLM
    #

    def ask(
        self,
        **kwargs
    ):

        prompt = (
            self.build_prompt(
                **kwargs
            )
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

        return response

    #
    # JSON Invocation
    #

    def invoke(
        self,
        **kwargs
    ):

        response = (
            self.ask(
                **kwargs
            )
        )

        try:

            return extract_json(
                response
            )

        except Exception:

            return self._repair_json(
                response
            )

    #
    # JSON Repair
    #

    def _repair_json(
        self,
        invalid_response: str
    ):

        print(
            "\nAttempting JSON repair...\n"
        )

        repair_prompt = f"""
The following output contains invalid JSON.

Return ONLY valid JSON.

{invalid_response}
"""

        repaired = ask(
            repair_prompt
        )

        print(
            "\n=== REPAIRED RESPONSE ===\n"
        )

        print(
            repaired
        )

        print(
            "\n=========================\n"
        )

        return extract_json(
            repaired
        )

    #
    # Future Compatibility
    #

    def invoke_json(
        self,
        **kwargs
    ):

        return self.invoke(
            **kwargs
        )

    #
    # Health Check
    #

    def info(
        self
    ):

        return {

            "agent":
                self.__class__.__name__,

            "prompt_file":
                self.prompt_file

        }