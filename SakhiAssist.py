import speech_recognition as sr
import pyttsx3
import os
import datetime
import webbrowser

# Initialize the engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')

# Print available voices once to help you choose
for index, voice in enumerate(voices):
    print(f"{index}: {voice.name} - {voice.id}")

engine.setProperty('voice', voices[8].id)  # Use index 1 or change if needed
engine.setProperty('rate', 150)

def speak(text):
    print(f"Sakhi 🗣: {text}")
    engine.say(text)
    engine.runAndWait()

def listen_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"🗣 You said: {command}")
            return command.lower().strip()
        except sr.UnknownValueError:
            speak("Sorry, I didn't understand. Please try again.")
            return ""
        except sr.RequestError:
            speak("Sorry, I'm having trouble connecting.")
            return ""

speak("Sakhi is ready. Say your command.")

while True:
    command = listen_command()

    if not command:
        continue

    elif "open chrome" in command:
        speak("Opening Chrome")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

    elif "open whatsapp" in command:
        speak("Opening WhatsApp Web")
        webbrowser.open("https://web.whatsapp.com")

    elif "open spotify" in command:
        speak("Opening Spotify")
        webbrowser.open("https://open.spotify.com")

    elif "open instagram" in command:
        speak("Opening Instagram")
        webbrowser.open("https://www.instagram.com")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open wikipedia" in command or "open wikipidia" in command:
        speak("Opening Wikipedia")
        webbrowser.open("https://www.wikipedia.org")

    elif "open vs code" in command or "open visual studio code" in command:
        speak("Opening Visual Studio Code")
        os.startfile("C:\\Users\\YourUsername\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe")  # UPDATE YOUR PATH

    elif "open apna college" in command:
        speak("Opening Apna College Website")
        webbrowser.open("https://www.apnacollege.in")

    elif "what's the time" in command or "tell me the time" in command:
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {time_now}")

    elif "what's the date" in command or "tell me the date" in command:
        date_today = datetime.datetime.now().strftime("%A, %d %B %Y")
        speak(f"Today's date is {date_today}")
        
    elif 'play' in command:
        song = command.replace('play', '')
        speak(f"Playing {song}")
        webbrowser.open(f"https://www.youtube.com/results?search_query=%7Bsong%7D")
        

    elif "play music commanded by me" in command:
        speak("As you wish Coding Queen, playing your song")
        os.startfile("C:\Users\gawad\OneDrive\Desktop")  # UPDATE PATH TO YOUR MUSIC FOLDER

    elif "play music" in command:
        speak("Playing your music folder")
        os.startfile("C:\Users\gawad\OneDrive\Desktop")  # UPDATE PATH TO YOUR MUSIC FOLDER

    elif "stop assistant" in command or "exit" in command:
        speak("Okay, see you soon!")
        break

    else:
        speak("Command not recognized. Please try again.")
