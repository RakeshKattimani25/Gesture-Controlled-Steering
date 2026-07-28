import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from utils import Utils
import pyautogui
import time

# -----------------------------
# MediaPipe Hand Landmarker
# -----------------------------
# Create Hand Landmarker
base_options = python.BaseOptions(model_asset_path="Steering_controller/models/hand_landmarker.task")

# To detect hand co-ordinates
options = vision.HandLandmarkerOptions(base_options=base_options,num_hands=2,running_mode=vision.RunningMode.VIDEO)

# creating hand detector object
hand_landmarker = vision.HandLandmarker.create_from_options(options)

# -----------------------------
# Webcam
# -----------------------------

# opening Webcam
cap = cv2.VideoCapture(1)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

get_angle = Utils()

prev_time = time.time()
current_speed = "STOP"
current_steering = "STRAIGHT"

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("Failed to load Video")
        break

    frame = cv2.flip(frame, 1)


    rgb_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

    # Converting Numpy to Mediapipe
    mp_img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

    timestamp = int(time.time()*1000)

    # Detecting hands
    result = hand_landmarker.detect_for_video(mp_img,timestamp)
    steering = "STRAIGHT"

    # Draw landmarks
    if result.hand_landmarks:
        h,w,c = frame.shape

        angle, distance = get_angle.get_steering_angle(result)

        if angle is not None:
            
            wrist1 = result.hand_landmarks[0][0]
            wrist2 = result.hand_landmarks[1][0]
            wrist1_x = int(wrist1.x*w)
            wrist1_y = int(wrist1.y*h)

            wrist2_x = int(wrist2.x*w)
            wrist2_y = int(wrist2.y*h)


            cv2.circle(frame,(wrist1_x, wrist1_y),10,(0,255,0),-1)
            cv2.circle(frame,(wrist2_x,wrist2_y),10,(255,0,0),-1)
            cv2.line(frame,(wrist1_x,wrist1_y),(wrist2_x,wrist2_y),(0,255,255),3)
            cv2.putText(frame,f"Angle :{angle:.2f}",(20,40),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

            # ------------------------
            # Forward / Reverse
            # ------------------------

            palm_position = distance            
            
            if palm_position < 0.35:

                if current_speed != "REVERSE":
                    pyautogui.keyUp("w")
                    pyautogui.keyDown("s")
                    current_speed = "REVERSE"

            else:

                if current_speed != "FORWARD":
                    pyautogui.keyUp("s")
                    pyautogui.keyDown("w")
                    current_speed = "FORWARD"

            # ------------------------
            # Steering
            # ------------------------

            if angle > 0.1:
                steering = "LEFT"

            elif angle < -0.08:
                steering = "RIGHT"

            else:
                steering = "STRAIGHT"

            if steering != current_steering:

                pyautogui.keyUp("a")
                pyautogui.keyUp("d")

                if steering == "LEFT":
                    pyautogui.keyDown("a")

                elif steering == "RIGHT":
                    pyautogui.keyDown("d")

                current_steering = steering

        else:

            pyautogui.keyUp("a")
            pyautogui.keyUp("d")
            pyautogui.keyUp("w")
            pyautogui.keyUp("s")

            current_steering = "STRAIGHT"
            current_speed = "STOP"

    # -----------------------------
    # FPS
    # -----------------------------

    curr_time = time.time()

    fps = 1 / (curr_time - prev_time)

    prev_time = curr_time

    cv2.putText(frame,
                f"FPS : {int(fps)}",
                (20,80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,255),
                2)

    cv2.imshow("Hand Detection", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
