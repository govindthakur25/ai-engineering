from openai import OpenAI
import dotenv
import os

dotenv.load_dotenv()

messages=[{
    'role': 'system',
    'content': '''You're a helpful assistant, you're name is Nova. Introduce yourself and
    provide shot and concise answers.'''
}]

llm = OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url=os.getenv('GROQ_BASE_URL')
)

def bot(message):
    messages.append({
        'role': 'user',
        'content': message
        })
    response = llm.chat.completions.create(
        model=os.getenv('LLM_MODEL'),
        messages=messages,
    )
    response_text = response.choices[0].message.content

    messages.append({'role': 'assistant', 'content': response_text})

    return response_text

def chat():
    while True:
        user_input=input('Ask something (press "q" to terminate): ').strip().lower()

        if user_input=='q':
            break

        bot_answer = bot(user_input);
        print(bot_answer)



def main():
    chat()

if __name__ == '__main__':
    main()