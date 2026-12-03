import random
import pyttsx3
import speech_recognition as sr
from googletrans import Translator

def speak(text, language="en", rate=150):
    engine = pyttsx3.init()
    engine.setProperty('rate', rate)
    voices = engine.getProperty('voices')
    if language == "en":
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voice', voices[1].id)
    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please speak, say exit or say joke to hear a joke:")
        audio = recognizer.listen(source)
    try:
        print("Recognizing speech...")
        text = recognizer.recognize_google(audio, language="en-US")
        print("You said: ", text)
        return text.lower()
    except sr.UnknownValueError:
        print("Could not understand the audio")
    except sr.RequestError:
        print("API Error")
    return ""

def translate_text(text, target_language="es"):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print("The translator text is ", translation.text)
    return translation.text

def display_language_options():
    print("Available translation language is:")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")
    choice = input("Enter the choice of language from 1 to 8: ")
    language_dict = {"1": "hi", "2": "ta", "3": "te", "4": "bn", "5": "mr", "6": "gu", "7": "ml", "8": "pa"}
    return language_dict.get(choice, "es")
def main():
    target_language = display_language_options()
    
    greetings = [
        "Hello there! How can I help you today?", 
        "Hi! Ready to translate or chat?", 
        "Greetings! What would you like to do?"
    ]
    unknown_responses = [
        "I didn't quite catch that. Could you please repeat?", 
        "Sorry, I am not sure how to handle that input.", 
        "Can you please say that differently?"
    ]
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the computer cross the road? Because it wanted to get to the other site!",
        "Parallel lines have so much in common. It’s a shame they’ll never meet."
    ]
    
    speak(random.choice(greetings))
    
    while True:
        original_text = speech_to_text()
        
        # Fixed: Trigger unknown responses when nothing/empty is heard
        if not original_text.strip():
            fallback = random.choice(unknown_responses)
            print("Response:", fallback)
            speak(fallback)
            continue
            
        if "exit" in original_text or "quit" in original_text:
            speak("Goodbye!")
            break
            
        if "joke" in original_text:
            selected_joke = random.choice(jokes)
            print("Joke:", selected_joke)
            speak(selected_joke)
            continue
            
        if "speak faster" in original_text:
            speak("Adjusting speech rate to faster.", rate=200)
            continue
        elif "speak slower" in original_text:
            speak("Adjusting speech rate to slower.", rate=100)
            continue
            
        try:
            translated_text = translate_text(original_text, target_language=target_language)
            speak(translated_text, language="en")
            print("Translation spoken out")
        except Exception as e:
            print("Error occurred during processing:", e)
            fallback = random.choice(unknown_responses)
            speak(fallback)

if __name__ == "__main__":
    main()