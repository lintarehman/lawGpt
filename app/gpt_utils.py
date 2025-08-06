
import os
from openai import AzureOpenAI # type: ignore
from dotenv import load_dotenv

load_dotenv()


client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
)

def ask_gpt(prompt):
    messages = [
        {"role": "system", "content": "You are a helpful legal assistant."},
        {"role": "user", "content": prompt}
    ]

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=messages
    )
    
    return response.choices[0].message.content

def classify_input(text):
    messages = [
        {"role": "system", "content": "Classify the user request as either 'chat' or 'petition'."},
        {"role": "user", "content": text}
    ]
    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=messages
    )
    return response.choices[0].message.content.strip().lower()
