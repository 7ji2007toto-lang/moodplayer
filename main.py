from groq import Groq
import os
from dotenv import load_dotenv
import sys

load_dotenv()
my_key = os.getenv('GROQ_API_KEY')
client = Groq()
def get_search_query(mood :str):
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"send me one search query a person that is {mood} should search for"
            }
        ]
    )
    print(completion.choices[0].message.content)

def main():
    print("Hello from moodplayer!")
    get_search_query(sys.argv[1])


if __name__ == "__main__":
    main()
