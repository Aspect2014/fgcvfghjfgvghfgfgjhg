import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text,language = 'en'):
    engine = pyttsx3.init()
    engine.say(text)
    engine.setProperty('rate', 150)  
    voices=engine.getProperty('voices')
    if language == 'en':
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voice', voices[1].id)
    engine.say(text)
    engine.runAndWait()
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please speak in ENGLISH...")
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio, language='en-US')
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
    return ""
def translate_text(text, dest_language):
    translator = Translator()
    translation = translator.translate(text, dest=dest_language)
    return translation.text
def display_language_options():
    print("Select the language you want to translate to:")
    print("1. Hindi")
    print("2. Spanish")
    print("3. French")
    print("4. German")
    print("5. Chinese")
    choice = input("Enter the number corresponding to your choice: ")
    language_map = {
        '1': 'hi',
        '2': 'es',
        '3': 'fr',
        '4': 'de',
        '5': 'zh-cn'
    }
    return language_map.get(choice, 'en')
def main():
    target_language = display_language_options()
    text = speech_to_text()
    if text:
        translated_text = translate_text(text, target_language)
        print(f"Translated Text: {translated_text}")
        speak(translated_text, language=target_language)
        print("translations spoken out successfully.")
main()
        
    
