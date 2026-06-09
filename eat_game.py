import cv2
import random
import time
import math

# Open webcam
cap = cv2.VideoCapture(0)

# Face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Game settings
score = 0
game_time = 60
start_time = time.time()

food_radius = 20
food_x = random.randint(80, 560)
food_y = random.randint(80, 400)

def new_food():
    return random.randint(80, 560), random.randint(80, 400)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Flip camera like mirror
    frame = cv2.flip(frame, 1)

    height, width, _ = frame.shape

    # Timer
    elapsed_time = int(time.time() - start_time)
    remaining_time = game_time - elapsed_time

    if remaining_time <= 0:
        cv2.putText(frame, "GAME OVER", (180, 220),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 4)

        cv2.putText(frame, f"Final Score: {score}", (190, 280),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 3)

        cv2.imshow("Face Eat Game", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        continue

    # Convert to grayscale for face detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5,
        minSize=(80, 80)
    )

    # Draw food
    cv2.circle(frame, (food_x, food_y), food_radius, (0, 0, 255), -1)
    cv2.putText(frame, "FOOD", (food_x - 30, food_y - 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    for (x, y, w, h) in faces:
        # Draw face box
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 255, 0), 3)

        # Face center
        face_center_x = x + w // 2
        face_center_y = y + h // 2

        cv2.circle(frame, (face_center_x, face_center_y), 8, (0, 255, 255), -1)

        # Distance between face center and food
        distance = math.sqrt((face_center_x - food_x) ** 2 + (face_center_y - food_y) ** 2)

        # If face touches food
        if distance < food_radius + w // 4:
            score += 1
            food_x, food_y = new_food()

    # Display score and time
    cv2.putText(frame, f"Score: {score}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)

    cv2.putText(frame, f"Time: {remaining_time}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 3)

    cv2.putText(frame, "Move your face to eat the food!", (120, 450),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)

    cv2.imshow("Face Eat Game", frame)

    # Press q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()