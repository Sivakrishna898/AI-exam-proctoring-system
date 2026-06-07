import cv2
import os

name = input("Enter Student Name: ")

os.makedirs("images", exist_ok=True)

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    cv2.imshow("Capture Student", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):

        filename = f"images/{name}.jpg"

        cv2.imwrite(filename, frame)

        print(f"{name} Registered Successfully")

        break

cap.release()
cv2.destroyAllWindows()