import pyttsx3

def text_to_speech(text, save_to_file=False, filename="output.mp3"):
    # Initialize the TTS engine
    engine = pyttsx3.init()

    # Optional: Set properties (rate, volume, voice)
    rate = engine.getProperty('rate')
    engine.setProperty('rate', 100)  # Slow down speaking speed

    volume = engine.getProperty('volume')
    engine.setProperty('volume', 1.0)  # Max volume

    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # Change index for male/female voice

    # Speak the text
    engine.say(text)

    if save_to_file:
        engine.save_to_file(text, filename)
        print(f"[✔] Audio saved to '{filename}'.")

    # Wait until speaking is finished
    engine.runAndWait()

if __name__ == "__main__":
    print("🗣️ Welcome to Text-to-Speech Converter")
    text_input = input("Enter text you want to convert to speech:\n> ")

    save_option = input("Do you want to save the speech to a file? (y/n): ").lower()
    save_to_file = save_option == 'y'

    if save_to_file:
        filename = input("Enter the filename (e.g., output.mp3): ")
        text_to_speech(text_input, save_to_file=True, filename=filename)
    else:
        text_to_speech(text_input)
