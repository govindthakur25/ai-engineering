from openai import OpenAI
import dotenv
import os

dotenv.load_dotenv()


class ChatBot:
    def __init__(self):
        self.messages = [{
            'role': 'system',
            'content': '''You're a helpful assistant, your name is Nova. Introduce yourself and
            provide shot and concise answers.'''
        }]

        self.llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url=os.getenv('GROQ_BASE_URL')
        )

        self.total_tokens = 0

    def send_user_message(self, message):
        self.messages.append({
            'role': 'user',
            'content': message
        })

    def send_assistant_message(self, message):
        self.messages.append({
            'role': 'assistant',
            'content': message
        })

    def bot(self, message):
        self.send_user_message(message=message)
        response = self.llm.chat.completions.create(
            model=os.getenv('LLM_MODEL'),
            messages=self.messages,
        )
        response_text = response.choices[0].message.content

        self.send_assistant_message(response_text)

        self.total_tokens += response.usage.total_tokens

        return response_text

    def chat(self):
        while True:
            user_input = input(
                'Ask something (press "q" to terminate): ').strip().lower()

            if user_input == 'q':
                break

            bot_answer = self.bot(user_input)
            print(bot_answer)

    def report(self):

        for message in self.messages:
            print(message)

        print(f'Total {self.total_tokens} tokens consumed')


def main():
    bot = ChatBot()
    bot.chat()
    bot.report()


if __name__ == '__main__':
    main()
