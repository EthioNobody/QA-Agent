from openai import OpenAI


class OllamaService:

    client = OpenAI(

        base_url=
        "http://localhost:11434/v1",

        api_key="ollama"

    )

    model = "qwen3:8b"

    @classmethod
    def generate(
        cls,
        prompt: str
    ):

        response = (
            cls.client.chat.completions.create(

                model=cls.model,

                messages=[

                    {
                        "role": "user",
                        "content": prompt
                    }

                ]

            )
        )

        return (

            response
            .choices[0]
            .message.content

        )


#
# Backward Compatibility
#

def ask(
    prompt: str
):

    return (
        OllamaService.generate(
            prompt
        )
    )