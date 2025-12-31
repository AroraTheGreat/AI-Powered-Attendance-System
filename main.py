import cv2
import csv
import os
from datetime import datetime

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("model/face_model.yml")

face_cascade = cv2.CascadeClassifier("data/haarcascade_frontalface.xml")

label_map = {}
idx = 0
for person in os.listdir("dataset"):
    label_map[idx] = person
    idx += 1

cam = cv2.VideoCapture(0)
marked = False

while True:
    ret, frame = cam.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x,y,w,h) in faces:
        id_, confidence = recognizer.predict(gray[y:y+h, x:x+w])

        if confidence < 70 and not marked:
            name = label_map[id_]
            date = datetime.now().strftime("%Y-%m-%d")
            time = datetime.now().strftime("%H:%M:%S")

            os.makedirs("attendance", exist_ok=True)
            file_exists = os.path.isfile("attendance/attendance.csv")

            with open("attendance/attendance.csv", "a", newline="") as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow(["Name","Date","Time"])
                writer.writerow([name, date, time])

            print(f"Attendance marked for {name}")
            marked = True

        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        cv2.putText(frame, label_map.get(id_,"Unknown"),
                    (x,y-10), cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

    cv2.imshow("Attendance System", frame)
    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()
