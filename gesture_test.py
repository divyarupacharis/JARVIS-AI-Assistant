import cv2
import mediapipe as mp
import threading
import time


# ============================================================
# JARVIS GESTURE CONTROL
# ============================================================

class GestureController:

    def __init__(self):

        self.running = False
        self.current_gesture = "NONE"
        self.last_gesture = "NONE"

        self.thread = None

        # MediaPipe
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6
        )


    # ========================================================
    # START CAMERA
    # ========================================================

    def start(self):

        if self.running:
            return

        self.running = True

        self.thread = threading.Thread(
            target=self.camera_loop,
            daemon=True
        )

        self.thread.start()

        print("📷 JARVIS camera started.")


    # ========================================================
    # STOP CAMERA
    # ========================================================

    def stop(self):

        self.running = False

        print("📷 JARVIS camera stopped.")


    # ========================================================
    # CAMERA LOOP
    # ========================================================

    def camera_loop(self):

        camera = cv2.VideoCapture(0)

        if not camera.isOpened():

            print("❌ Could not open camera.")

            self.running = False

            return


        while self.running:

            success, frame = camera.read()

            if not success:
                continue


            # Mirror camera
            frame = cv2.flip(frame, 1)


            # Convert BGR → RGB
            rgb_frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )


            # Detect hands
            results = self.hands.process(rgb_frame)


            gesture = "NO HAND"


            if results.multi_hand_landmarks:

                hand = results.multi_hand_landmarks[0]


                # Draw hand
                self.mp_draw.draw_landmarks(
                    frame,
                    hand,
                    self.mp_hands.HAND_CONNECTIONS
                )


                # Landmarks
                index_tip = hand.landmark[8]
                index_pip = hand.landmark[6]

                middle_tip = hand.landmark[12]
                middle_pip = hand.landmark[10]

                ring_tip = hand.landmark[16]
                ring_pip = hand.landmark[14]

                pinky_tip = hand.landmark[20]
                pinky_pip = hand.landmark[18]


                # Count raised fingers
                fingers = 0


                if index_tip.y < index_pip.y:
                    fingers += 1


                if middle_tip.y < middle_pip.y:
                    fingers += 1


                if ring_tip.y < ring_pip.y:
                    fingers += 1


                if pinky_tip.y < pinky_pip.y:
                    fingers += 1


                # Gesture
                if fingers == 4:

                    gesture = "OPEN PALM"

                elif fingers == 3:

                    gesture = "THREE FINGERS"

                elif fingers == 2:

                    gesture = "TWO FINGERS"

                elif fingers == 1:

                    gesture = "ONE FINGER"

                elif fingers == 0:

                    gesture = "FIST"


            # Save current gesture
            self.current_gesture = gesture


            # Detect change
            if gesture != self.last_gesture:

                print("🤖 Gesture:", gesture)

                self.last_gesture = gesture


            # Display title
            cv2.putText(
                frame,
                "JARVIS AI",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )


            # Display gesture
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
                "Press Q to close camera",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
            )


            # Camera window
            cv2.imshow(
                "JARVIS Camera",
                frame
            )


            # Q
            if cv2.waitKey(1) & 0xFF == ord("q"):

                self.running = False

                break


            time.sleep(0.01)


        camera.release()

        cv2.destroyAllWindows()


        print("📷 Camera thread stopped.")


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    controller = GestureController()

    controller.start()

    try:

        while controller.running:

            time.sleep(1)

    except KeyboardInterrupt:

        controller.stop()