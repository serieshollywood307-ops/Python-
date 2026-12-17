import os
import sys
import subprocess
import tempfile
import webbrowser

import requests

NEWS_API_KEY = os.environ.get("NEWS_API_KEY")

music_library = {
    "skyfall": "https://www.youtube.com/watch?v=DeumyOzKqgI",
    "believer": "https://www.youtube.com/watch?v=7wtfhZwyrC0",
    "favorite": "https://www.youtube.com/watch?v=kJQP7kiw5Fk",
}


def speak(text):
    """Speak a short response when gTTS and mpv are available."""
    print(f"\nAssistant: {text}")
    audio_path = None
    try:
        from gtts import gTTS

        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as audio_file:
            audio_path = audio_file.name
        tts = gTTS(text=text, lang="en")
        tts.save(audio_path)
        subprocess.run(["mpv", "--really-quiet", audio_path], check=False, timeout=60)
    except Exception:
        # Text output remains available if audio dependencies are unavailable.
        pass
    finally:
        if audio_path and os.path.exists(audio_path):
            os.remove(audio_path)


def fetch_news():
    if not NEWS_API_KEY:
        return "Set the NEWS_API_KEY environment variable to enable news headlines."

    try:
        response = requests.get(
            "https://newsapi.org/v2/top-headlines",
            params={"country": "in", "apiKey": NEWS_API_KEY},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
    except (requests.exceptions.RequestException, ValueError):
        return "Unable to fetch news right now."

    articles = data.get("articles", []) if isinstance(data, dict) else []
    headlines = [
        article.get("title")
        for article in articles
        if isinstance(article, dict) and isinstance(article.get("title"), str) and article["title"].strip()
    ][:3]
    if not headlines:
        return "No news headlines are currently available."
    return "Here are the top news headlines: " + ". ".join(headlines)


def process_command(command):
    command = command.lower()
    if "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
    elif "play" in command:
        song = command.replace("play", "", 1).strip()
        if song in music_library:
            speak(f"Playing {song}")
            webbrowser.open(music_library[song])
        else:
            speak(f"Song {song} not found in library.")
    elif "news" in command:
        speak(fetch_news())
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        raise SystemExit
    else:
        speak("Command not recognized.")


def main():
    speak("Assistant is online. How can I help?")
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input:
                process_command(user_input)
        except KeyboardInterrupt:
            speak("Powering off.")
            break


if __name__ == "__main__":
    main()
