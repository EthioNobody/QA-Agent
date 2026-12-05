from openai import OpenAI

print("Starting...")

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

print("Connected to client...")

try:
    response = client.chat.completions.create(
        model="qwen3:8b",
        messages=[
            {
                "role": "user",
                "content": "Reply only with OK"
            }
        ]
    )

    print("Response received:")
    print(response)

    print("Content:")
    print(response.choices[0].message.content)

except Exception as e:
    print("ERROR:")
    print(e)