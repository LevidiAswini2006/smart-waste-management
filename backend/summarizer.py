# summarizer.py
import openai

openai.api_key = "your_openai_api_key_here"

def get_precaution_summary(waste_type):
    prompt = f"What precautions should be taken for managing {waste_type} waste in cities?"
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response['choices'][0]['message']['content']
