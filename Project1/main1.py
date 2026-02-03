
import pyttsx3

if __name__ == "__main__":
    print("Welcome to RoboSpeaker 1.1 (Windows Version)")
   

    engine = pyttsx3.init()

    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)  # 0 = Male, 1 = Female


    x = input("Enter what you want me to speak: ")
    engine.say(x)

    engine.runAndWait()
