import pyttsx3
import speech_recognition as sr
import time
import webbrowser
import subprocess
import pyautogui
import os


# ============================================================
# JARVIS VOICE ENGINE
# ============================================================

engine = pyttsx3.init()

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


def speak(text):
    print("🤖 JARVIS:", text)

    engine.say(text)
    engine.runAndWait()


# ============================================================
# SPEECH RECOGNITION
# ============================================================

recognizer = sr.Recognizer()

# Your working microphone
MICROPHONE_INDEX = 9


def listen():
    """Listen to the microphone and convert speech to text."""

    try:

        with sr.Microphone(device_index=MICROPHONE_INDEX) as source:

            print("\n🎤 Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            try:

                audio = recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=7
                )

            except sr.WaitTimeoutError:

                print("⏱️ No speech detected.")
                return ""

        print("🔎 Processing...")

        try:

            command = recognizer.recognize_google(audio)

            command = command.lower()

            print("👤 YOU:", command)

            return command

        except sr.UnknownValueError:

            print("❌ I could not understand you.")
            return ""

        except sr.RequestError:

            print("❌ Speech recognition service is unavailable.")
            return ""

    except Exception as error:

        print("❌ Microphone error:", error)
        return ""


# ============================================================
# WAKE WORD
# ============================================================

def wait_for_wake_word():

    print("\n========================================")
    print("🤖 JARVIS IS WAITING")
    print("Say: Hey Jarvis")
    print("========================================")

    while True:

        command = listen()

        if command == "":
            continue

        if "hey jarvis" in command:

            speak("Yes, sir. I'm listening.")
            return

        elif "jarvis" in command:

            speak("Yes, sir. I'm listening.")
            return


# ============================================================
# OPEN CHROME
# ============================================================

def open_chrome():

    chrome_paths = [

        r"C:\Program Files\Google\Chrome\Application\chrome.exe",

        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",

        os.path.expandvars(
            r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"
        )
    ]

    for path in chrome_paths:

        if os.path.exists(path):

            speak("Opening Google Chrome, sir.")

            subprocess.Popen(path)

            return

    speak("I could not find Google Chrome.")


# ============================================================
# TAKE SCREENSHOT
# ============================================================

def take_screenshot():

    speak("Taking screenshot, sir.")

    try:

        filename = "jarvis_screenshot.png"

        screenshot = pyautogui.screenshot()

        screenshot.save(filename)

        full_path = os.path.abspath(filename)

        print("📸 Screenshot saved:", full_path)

        speak("Screenshot saved successfully.")

    except Exception as error:

        print("Screenshot error:", error)

        speak("I could not take the screenshot.")


# ============================================================
# PROCESS COMMAND
# ============================================================

def process_command(command):

    # --------------------------------------------------------
    # OPEN CHROME
    # --------------------------------------------------------

    if (
        "open chrome" in command
        or "open google chrome" in command
    ):

        open_chrome()


    # --------------------------------------------------------
    # OPEN YOUTUBE
    # --------------------------------------------------------

    elif "open youtube" in command:

        speak("Opening YouTube, sir.")

        webbrowser.open(
            "https://www.youtube.com"
        )


    # --------------------------------------------------------
    # OPEN GOOGLE
    # --------------------------------------------------------

    elif "open google" in command:

        speak("Opening Google, sir.")

        webbrowser.open(
            "https://www.google.com"
        )


    # --------------------------------------------------------
    # OPEN GITHUB
    # --------------------------------------------------------

    elif "open github" in command:

        speak("Opening GitHub, sir.")

        webbrowser.open(
            "https://github.com"
        )


    # --------------------------------------------------------
    # OPEN CHATGPT
    # --------------------------------------------------------

    elif "open chatgpt" in command:

        speak("Opening ChatGPT, sir.")

        webbrowser.open(
            "https://chatgpt.com"
        )


    # --------------------------------------------------------
    # OPEN NOTEPAD
    # --------------------------------------------------------

    elif "open notepad" in command:

        speak("Opening Notepad, sir.")

        subprocess.Popen(
            "notepad.exe"
        )


    # --------------------------------------------------------
    # OPEN CALCULATOR
    # --------------------------------------------------------

    elif (
        "open calculator" in command
        or "open calc" in command
    ):

        speak("Opening Calculator, sir.")

        subprocess.Popen(
            "calc.exe"
        )


    # --------------------------------------------------------
    # OPEN FILE EXPLORER
    # --------------------------------------------------------

    elif (
        "open file explorer" in command
        or "open explorer" in command
    ):

        speak("Opening File Explorer, sir.")

        subprocess.Popen(
            "explorer.exe"
        )


    # --------------------------------------------------------
    # OPEN COMMAND PROMPT
    # --------------------------------------------------------

    elif (
        "open command prompt" in command
        or "open cmd" in command
    ):

        speak("Opening Command Prompt, sir.")

        subprocess.Popen(
            "cmd.exe"
        )


    # --------------------------------------------------------
    # OPEN POWERSHELL
    # --------------------------------------------------------

    elif "open powershell" in command:

        speak("Opening PowerShell, sir.")

        subprocess.Popen(
            "powershell.exe"
        )


    # --------------------------------------------------------
    # OPEN VS CODE
    # --------------------------------------------------------

    elif (
        "open vs code" in command
        or "open visual studio code" in command
        or "open code" in command
    ):

        speak("Opening Visual Studio Code, sir.")

        try:

            subprocess.Popen(
                "code"
            )

        except Exception:

            speak("Visual Studio Code command was not found.")


    # --------------------------------------------------------
    # TAKE SCREENSHOT
    # --------------------------------------------------------

    elif (
        "take screenshot" in command
        or "take a screenshot" in command
        or "screenshot" in command
    ):

        take_screenshot()


    # --------------------------------------------------------
    # HELLO
    # --------------------------------------------------------

    elif "hello" in command:

        speak(
            "Hello, sir. How can I help you?"
        )


    # --------------------------------------------------------
    # HOW ARE YOU
    # --------------------------------------------------------

    elif "how are you" in command:

        speak(
            "I am operating perfectly, sir."
        )


    # --------------------------------------------------------
    # GOOD MORNING
    # --------------------------------------------------------

    elif "good morning" in command:

        speak(
            "Good morning, sir. I hope you are having a great day."
        )


    # --------------------------------------------------------
    # WHO ARE YOU
    # --------------------------------------------------------

    elif "who are you" in command:

        speak(
            "I am JARVIS, your personal artificial intelligence assistant."
        )


    # --------------------------------------------------------
    # YOUR NAME
    # --------------------------------------------------------

    elif "your name" in command:

        speak(
            "My name is JARVIS, sir."
        )


    # --------------------------------------------------------
    # TIME
    # --------------------------------------------------------

    elif (
        "what time" in command
        or "current time" in command
        or "tell me the time" in command
    ):

        current_time = time.strftime(
            "%I:%M %p"
        )

        speak(
            "The current time is "
            + current_time
        )


    # --------------------------------------------------------
    # DATE
    # --------------------------------------------------------

    elif (
        "what date" in command
        or "today's date" in command
        or "what is the date" in command
    ):

        current_date = time.strftime(
            "%A, %B %d, %Y"
        )

        speak(
            "Today is "
            + current_date
        )


    # --------------------------------------------------------
    # SHUTDOWN
    # --------------------------------------------------------

    elif (
        "shutdown jarvis" in command
        or "exit jarvis" in command
        or "goodbye jarvis" in command
        or "go to sleep" in command
    ):

        speak(
            "Shutting down JARVIS. Goodbye, sir."
        )

        return False


    # --------------------------------------------------------
    # UNKNOWN COMMAND
    # --------------------------------------------------------

    else:

        speak(
            "I heard you say "
            + command
        )

    return True


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():

    print()
    print("========================================")
    print("              J.A.R.V.I.S")
    print("         PERSONAL AI ASSISTANT")
    print("========================================")
    print("🎤 Microphone:", MICROPHONE_INDEX)
    print("🟢 Status: ONLINE")
    print("========================================")

    speak(
        "Good morning, sir."
    )

    speak(
        "JARVIS is online."
    )

    while True:

        # Wait for wake word
        wait_for_wake_word()

        # Listen for command
        command = listen()

        if command == "":

            speak(
                "I did not hear a command."
            )

            continue

        # Process command
        should_continue = process_command(
            command
        )

        # Shutdown
        if not should_continue:

            break

        time.sleep(1)


# ============================================================
# START JARVIS
# ============================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\n")
        print("🛑 JARVIS stopped by keyboard.")

        try:
            speak(
                "JARVIS shutting down."
            )
        except:
            pass

    except Exception as error:

        print()
        print("❌ JARVIS ERROR:")
        print(error)