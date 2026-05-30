from openai import OpenAI

import os

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(
    api_key=api_key
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistant named Leo like alexa or google Cloud. You are helpful, creative, clever, and very friendly."},
        {"role": "user", "content": "What is coding?"}
    ]
)

print(completion.choices[0].message.content)