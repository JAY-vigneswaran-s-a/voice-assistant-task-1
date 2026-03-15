import pyttsx3
import datetime
import webbrowser

def speak(text):
    """Fresh voice engine for each call"""
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.say(text)
        engine.runAndWait()
    except:
        pass

# Start message
speak("Voice assistant is ready how can I help you")

print("Voice Assistant Ready")
print("Type: date, time, search for [topic], exit")

while True:
    try:
        cmd = input("You: ").lower().strip()
        
        if "date" in cmd:
            d = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"The date is {d}")
            
        elif "time" in cmd:
            t = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {t}")
            
        elif "search" in cmd:
            topic = cmd.replace("search for", "").strip()
            if topic:
                speak(f"Searching for {topic}")
                webbrowser.open(f"https://www.google.com/search?q={topic}")
                
        elif "exit" in cmd:
            speak("Goodbye")
            break
            
    except:
        speak("Goodbye")
        break
