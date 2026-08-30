import speech_recognition as sr
import pyttsx3
import cv2
import mediapipe as mp
import webbrowser
import datetime
import os
import time
import re
import urllib.parse


# ============================================================
# JARVIS AI ASSISTANT
# VOICE + CAMERA + GESTURES + YOUTUBE + MATH + GOOGLE
# ============================================================


# ============================================================
# VOICE ENGINE
# ============================================================

engine = pyttsx3.init()

engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


def speak(text):
    print("JARVIS:", text)

    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as error:
        print("Voice error:", error)


# ============================================================
# SPEECH RECOGNITION
# MAXIMUM LISTENING TIME = 10 SECONDS
# ============================================================

recognizer = sr.Recognizer()


def listen():

    with sr.Microphone() as source:

        print("\n🎤 Listening...")

        try:

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            audio = recognizer.listen(
                source,
                timeout=10,
                phrase_time_limit=10
            )

        except sr.WaitTimeoutError:

            print("⏱️ No speech detected within 10 seconds.")

            return ""

        except Exception as error:

            print("Microphone error:", error)

            return ""

    print("🔄 Processing...")

    try:

        command = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        command = command.lower().strip()

        print("YOU:", command)

        return command

    except sr.UnknownValueError:

        print("❌ Could not understand.")

        return ""

    except sr.RequestError:

        print("❌ Speech recognition service unavailable.")

        return ""


# ============================================================
# TIME
# ============================================================

def tell_time():

    current_time = datetime.datetime.now().strftime(
        "%I:%M %p"
    )

    speak(
        f"The time is {current_time}"
    )


# ============================================================
# DATE
# ============================================================

def tell_date():

    current_date = datetime.datetime.now().strftime(
        "%A, %d %B %Y"
    )

    speak(
        f"Today is {current_date}"
    )


# ============================================================
# YOUTUBE
# ============================================================

def open_youtube():

    speak(
        "Opening YouTube."
    )

    webbrowser.open(
        "https://www.youtube.com"
    )


def play_youtube_song(song):

    song = song.strip()

    if not song:

        speak(
            "Please tell me the song name."
        )

        return


    print(
        "🎵 Song:",
        song
    )


    speak(
        f"Searching YouTube for {song}."
    )


    encoded_song = urllib.parse.quote_plus(
        song
    )


    youtube_search_url = (
        "https://www.youtube.com/results?search_query="
        + encoded_song
    )


    webbrowser.open(
        youtube_search_url
    )


# ============================================================
# OPEN YOUTUBE AND ASK SONG
# ============================================================

def youtube_mode():

    open_youtube()

    time.sleep(2)

    speak(
        "Which song would you like to play?"
    )

    song = listen()

    if song:

        play_youtube_song(song)

    else:

        speak(
            "I did not hear the song name."
        )


# ============================================================
# DIRECT PLAY COMMAND
# ============================================================

def handle_play_command(command):

    text = command.lower().strip()


    if not text.startswith("play "):

        return False


    song = text[5:].strip()


    # Remove "on YouTube"
    song = re.sub(
        r"\s+on\s+youtube\s*$",
        "",
        song,
        flags=re.IGNORECASE
    )


    # Remove "in YouTube"
    song = re.sub(
        r"\s+in\s+youtube\s*$",
        "",
        song,
        flags=re.IGNORECASE
    )


    if song:

        play_youtube_song(song)

    else:

        youtube_mode()


    return True


# ============================================================
# OPEN YOUTUBE AND PLAY
#
# Example:
# "open youtube and play believer"
# ============================================================

def youtube_and_play(command):

    text = command.lower().strip()


    if "youtube" not in text:

        return False


    if "play" not in text:

        return False


    parts = re.split(
        r"\bplay\b",
        text,
        maxsplit=1
    )


    if len(parts) < 2:

        return False


    song = parts[1].strip()


    song = re.sub(
        r"\s+on\s+youtube\s*$",
        "",
        song,
        flags=re.IGNORECASE
    )


    if song:

        open_youtube()

        time.sleep(2)

        play_youtube_song(song)

        return True


    return False


# ============================================================
# MATH CALCULATOR
# ============================================================

def solve_math(command):

    text = command.lower()


    # Remove common phrases
    phrases = [
        "what is",
        "what's",
        "calculate",
        "calculate the",
        "solve",
        "solve the",
        "tell me",
        "can you calculate",
        "please calculate",
        "answer",
        "equals",
        "equal to"
    ]


    for phrase in phrases:

        text = text.replace(
            phrase,
            ""
        )


    # Spoken operators
    replacements = [

        ("multiplied by", "*"),

        ("divided by", "/"),

        ("times", "*"),

        ("multiply", "*"),

        ("divide", "/"),

        ("plus", "+"),

        ("add", "+"),

        ("minus", "-"),

        ("subtract", "-")
    ]


    for word, symbol in replacements:

        text = text.replace(
            word,
            symbol
        )


    # Number words
    number_words = {

        "zero": "0",

        "one": "1",

        "two": "2",

        "three": "3",

        "four": "4",

        "five": "5",

        "six": "6",

        "seven": "7",

        "eight": "8",

        "nine": "9",

        "ten": "10",

        "eleven": "11",

        "twelve": "12",

        "thirteen": "13",

        "fourteen": "14",

        "fifteen": "15",

        "sixteen": "16",

        "seventeen": "17",

        "eighteen": "18",

        "nineteen": "19",

        "twenty": "20",

        "thirty": "30",

        "forty": "40",

        "fifty": "50",

        "sixty": "60",

        "seventy": "70",

        "eighty": "80",

        "ninety": "90"
    }


    for word, number in number_words.items():

        text = re.sub(
            r"\b" + word + r"\b",
            number,
            text
        )


    expression = text.replace(
        " ",
        ""
    )


    if not expression:

        return False


    # Security check
    if not re.fullmatch(
        r"[0-9+\-*/().]+",
        expression
    ):

        return False


    if not re.search(
        r"[+\-*/]",
        expression
    ):

        return False


    try:

        result = eval(
            expression,
            {
                "__builtins__": None
            },
            {}
        )


        if float(result).is_integer():

            result_text = str(
                int(result)
            )

        else:

            result_text = str(
                round(result, 4)
            )


        print(
            f"🧮 {expression} = {result_text}"
        )


        speak(
            f"The answer is {result_text}."
        )


        # Open Google
        google_url = (
            "https://www.google.com/search?q="
            + urllib.parse.quote_plus(expression)
        )


        webbrowser.open(
            google_url
        )


        return True


    except Exception:

        return False


# ============================================================
# GOOGLE QUESTION / MEANING / PROBLEM SEARCH
# ============================================================

def google_question(command):

    question = command.strip()


    if not question:

        return False


    question_words = [

        "what is",

        "what are",

        "who is",

        "who are",

        "where is",

        "where are",

        "when is",

        "when was",

        "when did",

        "why is",

        "why are",

        "how is",

        "how are",

        "how to",

        "how do",

        "how can",

        "meaning of",

        "meaning",

        "define",

        "definition",

        "explain",

        "explanation",

        "tell me about",

        "problem",

        "solve this",

        "solution",

        "difference between",

        "advantages of",

        "disadvantages of"
    ]


    is_question = any(
        word in question
        for word in question_words
    )


    if not is_question:

        return False


    print(
        "🔎 Google search:",
        question
    )


    speak(
        "I will search Google for the solution."
    )


    google_url = (
        "https://www.google.com/search?q="
        + urllib.parse.quote_plus(question)
    )


    webbrowser.open(
        google_url
    )


    return True


# ============================================================
# OPEN WEBSITES
# ============================================================

def open_website(command):

    if "google" in command:

        speak(
            "Opening Google."
        )

        webbrowser.open(
            "https://www.google.com"
        )

        return True


    if "github" in command:

        speak(
            "Opening GitHub."
        )

        webbrowser.open(
            "https://github.com"
        )

        return True


    if (
        "chatgpt" in command
        or "chat gpt" in command
    ):

        speak(
            "Opening ChatGPT."
        )

        webbrowser.open(
            "https://chatgpt.com"
        )

        return True


    return False


# ============================================================
# WINDOWS APPLICATIONS
# ============================================================

def open_application(command):

    if "calculator" in command:

        speak(
            "Opening calculator."
        )

        os.system(
            "start calc"
        )

        return True


    if "notepad" in command:

        speak(
            "Opening Notepad."
        )

        os.system(
            "start notepad"
        )

        return True


    if (
        "file explorer" in command
        or "open files" in command
    ):

        speak(
            "Opening File Explorer."
        )

        os.system(
            "start explorer"
        )

        return True


    return False


# ============================================================
# MEDIAPIPE HANDS
# ============================================================

mp_hands = mp.solutions.hands

mp_draw = mp.solutions.drawing_utils


hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)


# ============================================================
# GESTURE DETECTION
# ============================================================

def detect_gesture(hand):

    landmarks = hand.landmark


    index_tip = landmarks[8]

    middle_tip = landmarks[12]

    ring_tip = landmarks[16]

    pinky_tip = landmarks[20]


    index_pip = landmarks[6]

    middle_pip = landmarks[10]

    ring_pip = landmarks[14]

    pinky_pip = landmarks[18]


    fingers = 0


    if index_tip.y < index_pip.y:

        fingers += 1


    if middle_tip.y < middle_pip.y:

        fingers += 1


    if ring_tip.y < ring_pip.y:

        fingers += 1


    if pinky_tip.y < pinky_pip.y:

        fingers += 1


    if fingers == 4:

        return "OPEN PALM"


    elif fingers == 3:

        return "THREE FINGERS"


    elif fingers == 2:

        return "TWO FINGERS"


    elif fingers == 1:

        return "ONE FINGER"


    elif fingers == 0:

        return "FIST"


    return "UNKNOWN"


# ============================================================
# CAMERA MODE
# ============================================================

def camera_mode():

    speak(
        "Camera mode activated."
    )


    camera = cv2.VideoCapture(0)


    if not camera.isOpened():

        speak(
            "I cannot access the camera."
        )

        return


    last_gesture = ""

    last_action_time = 0


    while True:

        success, frame = camera.read()


        if not success:

            print(
                "Camera error."
            )

            break


        # Mirror camera
        frame = cv2.flip(
            frame,
            1
        )


        # Convert image
        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )


        # Detect hands
        results = hands.process(
            rgb_frame
        )


        gesture = "NO HAND"


        if results.multi_hand_landmarks:

            hand = results.multi_hand_landmarks[0]


            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )


            gesture = detect_gesture(
                hand
            )


        # ----------------------------------------------------
        # CAMERA UI
        # ----------------------------------------------------

        cv2.putText(
            frame,
            "JARVIS CAMERA",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )


        cv2.putText(
            frame,
            "Gesture: " + gesture,
            (20, 85),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )


        cv2.putText(
            frame,
            "ONE FINGER = PHOTO",
            (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )


        cv2.putText(
            frame,
            "Q = EXIT",
            (20, 150),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )


        cv2.imshow(
            "JARVIS Camera",
            frame
        )


        # ----------------------------------------------------
        # GESTURE ACTION
        # ----------------------------------------------------

        current_time = time.time()


        # ☝️ ONE FINGER = PHOTO
        if (
            gesture == "ONE FINGER"
            and last_gesture != "ONE FINGER"
            and current_time - last_action_time > 2
        ):

            filename = datetime.datetime.now().strftime(
                "jarvis_photo_%Y%m%d_%H%M%S.jpg"
            )


            cv2.imwrite(
                filename,
                frame
            )


            print(
                "📸 Photo captured:",
                filename
            )


            speak(
                "Photo captured successfully."
            )


            last_action_time = current_time


        # ✌️ TWO FINGERS
        elif (
            gesture == "TWO FINGERS"
            and last_gesture != "TWO FINGERS"
            and current_time - last_action_time > 2
        ):

            speak(
                "Next command detected."
            )


            last_action_time = current_time


        # ✋ OPEN PALM
        elif (
            gesture == "OPEN PALM"
            and last_gesture != "OPEN PALM"
            and current_time - last_action_time > 2
        ):

            speak(
                "Stop command detected."
            )


            last_action_time = current_time


        # ✊ FIST
        elif (
            gesture == "FIST"
            and last_gesture != "FIST"
            and current_time - last_action_time > 2
        ):

            speak(
                "Cancel command detected."
            )


            last_action_time = current_time


        last_gesture = gesture


        # ----------------------------------------------------
        # Q = EXIT
        # ----------------------------------------------------

        if cv2.waitKey(1) & 0xFF == ord("q"):

            break


    camera.release()

    cv2.destroyAllWindows()


    speak(
        "Camera mode deactivated."
    )


# ============================================================
# COMMAND PROCESSOR
# ============================================================

def process_command(command):

    if command == "":

        return True


    # --------------------------------------------------------
    # GREETING
    # --------------------------------------------------------

    if (
        "hello" in command
        or "hi jarvis" in command
    ):

        speak(
            "Hello sir. How can I help you?"
        )


    # --------------------------------------------------------
    # GOOD MORNING
    # --------------------------------------------------------

    elif "good morning" in command:

        speak(
            "Good morning sir. I am ready."
        )


    # --------------------------------------------------------
    # HOW ARE YOU
    # --------------------------------------------------------

    elif "how are you" in command:

        speak(
            "I am operating perfectly sir."
        )


    # --------------------------------------------------------
    # TIME
    # --------------------------------------------------------

    elif "time" in command:

        tell_time()


    # --------------------------------------------------------
    # DATE
    # --------------------------------------------------------

    elif "date" in command:

        tell_date()


    # --------------------------------------------------------
    # CAMERA
    # --------------------------------------------------------

    elif (
        "open camera" in command
        or "camera mode" in command
        or command == "camera"
    ):

        camera_mode()


    # --------------------------------------------------------
    # OPEN YOUTUBE AND PLAY
    # --------------------------------------------------------

    elif (
        "youtube" in command
        and "play" in command
    ):

        youtube_and_play(
            command
        )


    # --------------------------------------------------------
    # PLAY SONG
    # --------------------------------------------------------

    elif command.startswith("play "):

        handle_play_command(
            command
        )


    # --------------------------------------------------------
    # OPEN YOUTUBE
    # --------------------------------------------------------

    elif (
        "open youtube" in command
        or command == "youtube"
    ):

        youtube_mode()


    # --------------------------------------------------------
    # MATH
    # --------------------------------------------------------

    elif solve_math(command):

        pass


    # --------------------------------------------------------
    # GOOGLE QUESTION
    # --------------------------------------------------------

    elif google_question(command):

        pass


    # --------------------------------------------------------
    # WEBSITES
    # --------------------------------------------------------

    elif open_website(command):

        pass


    # --------------------------------------------------------
    # WINDOWS APPLICATIONS
    # --------------------------------------------------------

    elif open_application(command):

        pass


    # --------------------------------------------------------
    # EXIT
    # --------------------------------------------------------

    elif (
        "exit" in command
        or "quit" in command
        or "stop jarvis" in command
        or "shutdown jarvis" in command
    ):

        speak(
            "Shutting down. Goodbye sir."
        )

        return False


    # --------------------------------------------------------
    # UNKNOWN
    # --------------------------------------------------------

    else:

        speak(
            "I heard you say " + command
        )


    return True


# ============================================================
# MAIN
# ============================================================

def main():

    print()

    print("=" * 60)

    print(
        "              🤖 JARVIS AI ASSISTANT"
    )

    print("=" * 60)

    print()


    speak(
        "Good morning sir. JARVIS is online."
    )


    speak(
        "Voice, camera, gesture, YouTube and Google systems are ready."
    )


    while True:

        try:

            command = listen()


            if not process_command(command):

                break


            time.sleep(1)


        except KeyboardInterrupt:

            print(
                "\nJARVIS stopped."
            )

            break


        except Exception as error:

            print(
                "ERROR:",
                error
            )

            time.sleep(2)


# ============================================================
# START JARVIS
# ============================================================

if __name__ == "__main__":

    main()