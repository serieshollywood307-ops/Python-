import os
import sys
import webbrowser
import requests
from gtts import gTTS

# --- SETTINGS ---
OPENAI_API_KEY = "sk-abcdef1234567890abcdef1234567890abcdef12"  # Agar OpenAI use karna ho
NEWS_API_KEY = "YOUR_NEWS_API_KEY"      # NewsAPI.org key

# Music Library Dictionary
music_library = {
    "skyfall": "https://www.youtube.com/watch?v=DeumyOzKqgI",
    "believer": "https://www.youtube.com/watch?v=7wtfhZwyrC0",
    "favorite": "https://www.youtube.com/watch?v=kJQP7kiw5Fk"
}

def speak(text):
    """Text to Speech function for Termux"""
    print(f"\n🤖 Jarvis: {text}")
    try:
        tts = gTTS(text=text, lang='en')
        tts.save("speech.mp3")
        os.system("mpv --really-quiet speech.mp3")
        os.remove("speech.mp3")
    except Exception as e:
        pass

def fetch_news():
    """Fetches top news headlines"""
    if NEWS_API_KEY == "YOUR_NEWS_API_KEY":
        return "Please set your News API key first."
    
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json()
        articles = data.get('articles', [])[:3]
        headlines = [a['title'] for a in articles]
        return "Here are the top news headlines: " + ". ".join(headlines)
    return "Unable to fetch news right now."

def process_command(command):
    """Processes text commands"""
    command = command.lower()

    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "play" in command:
        song = command.replace("play", "").strip()
        if song in music_library:
            speak(f"Playing {song}")
            webbrowser.open(music_library[song])
        else:
            speak(f"Song {song} not found in library.")

    elif "news" in command:
        news_data = fetch_news()
        speak(news_data)

    elif "exit" in command or "quit" in command:
        speak("Goodbye, boss!")
        sys.exit()

    else:
        speak("Command not recognized. Trying to process via AI...")

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    speak("Initializing Jarvis...")
    speak("Ya, I am online! How can I help you?")

    while True:
        try:
            user_input = input("\n🗣️ You: ")
            if user_input.strip() != "":
                process_command(user_input)
        except KeyboardInterrupt:
            speak("Powering off.")
            break

