import cv2
import winsound
cam = cv2.VideoCapture(0)
while cam.isOpened():
    ret, frame_1 = cam.read()
    ret, frame_2 = cam.read()
    diff = cv2.absdiff(frame_1, frame_2)
    grey = cv2.cvtColor(diff, cv2.COLOR_RGB2GRAY)
    trail = cv2.GaussianBlur(grey, (5, 5), 0)
    _, thresh = cv2.threshold(trail, 20, 255, cv2.THRESH_BINARY)
    dia = cv2.dilate(thresh, None, iterations = 5)
    contouring, _ = cv2.findContours(dia, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    for c in contouring:
        if cv2.contourArea(c) < 5000:   
            continue
        x, y, w, h = cv2.boundingRect(c)
        cv2.rectangle(frame_1, (x, y), (x+w, y+h), (0, 0, 255), 5)
        winsound.Beep(500, 100)
    if cv2.waitKey(10) == ord('x'):
        break
    cv2.imshow('GG cam', frame_1) 