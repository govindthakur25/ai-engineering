from openai import OpenAI
import dotenv
import os

dotenv.load_dotenv()

llm = OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url=os.getenv('GROQ_BASE_URL')
)

def bot(message):
    response = llm.chat.completions.create(
        model=os.getenv('LLM_MODEL'),
        messages=[{'role': 'user', 'content': message}],
    )
    return response.choices[0].message.content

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