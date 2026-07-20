import speech_recognition as sr
import pyttsx3
from deep_translator import GoogleTranslator

# Initialize text-to-speech engine
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()

# Speech-to-Text: Recognize spoken language (English)
def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Please speak now in English...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        print("🔍 Recognizing speech...")
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"✅ You said: {text}")
        return text

    except sr.UnknownValueError:
        print("❌ Could not understand the audio.")

    except sr.RequestError as e:
        print(f"❌ API Error: {e}")

    return ""

# Translate text using Deep Translator
def translate_text(text, target_language="es"):
    try:
        translated_text = GoogleTranslator(
            source='auto',
            target=target_language
        ).translate(text)

        print(f"🌍 Translated text: {translated_text}")
        return translated_text

    except Exception as e:
        print(f"❌ Translation Error: {e}")
        return ""

# Display language options
def display_language_options():
    print("\n🌐 Available translation languages:")
    print("1. French (fr)")
    print("2. German (de)")
    print("3. Latin (la)")
    print("4. Spanish (es)")
    print("5. Hindi (hi)")
    print("6. Japanese (ja)")
    print("7. Arabic (ar)")
    print("8. Dutch (nl)")
    
    choice = input("\nPlease select the target language number: ")

    language_dict = {
        "1": "fr",
        "2": "de",
        "3": "la",
        "4": "es",
        "5": "hi",
        "6": "ja",
        "7": "ar",
        "8": "nl"
    }

    return language_dict.get(choice, "es")

# Main function
def main():
    target_language = display_language_options()

    original_text = speech_to_text()

    if original_text:
        translated_text = translate_text(
            original_text,
            target_language
        )

        if translated_text:
            print("\n🔊 Speaking translated text...")
            speak(translated_text)
            print("✅ Translation spoken out!")

if __name__ == "__main__":
    main()