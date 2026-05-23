from groq import Groq
import yt_dlp
import os
from dotenv import load_dotenv
import sys
import subprocess

load_dotenv()
my_key = os.getenv('GROQ_API_KEY')
client = Groq()
def get_search_query(mood :str):
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"send me one search query for songs for a person that is {mood} should search for just query nothing else, this is for a program that needs a search query plzzzz"
            }
        ]
    )
    return (completion.choices[0].message.content)
import yt_dlp

def play(search_query):
    opts = {
        'quiet': True,
        'format': 'bestaudio',
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(f"scsearch1:{search_query}", download=False)
        url = info['entries'][0]['url']
        result = subprocess.run(["mpv", url], capture_output=True, text=True)
        print(result.stdout)
def main():
    print("Hello from moodplayer!")
    play(get_search_query(sys.argv[1]))



if __name__ == "__main__":
    main()
