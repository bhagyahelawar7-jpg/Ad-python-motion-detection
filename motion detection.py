import cv2


cap = cv2.VideoCapture(r"C:\Users\Bhagya\Downloads\shreya2.mp4")


ret, prev_frame = cap.read()


if not ret:
    print("Error: Cannot read the video")
    cap.release()
    exit()

prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)

while True:

  
    ret, frame = cap.read()

    
    if not ret:
        break

    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

   
    diff = cv2.absdiff(prev_gray, gray)

  
    motion = cv2.threshold(
        diff, 30, 255, cv2.THRESH_BINARY
    )[1]

    cv2.imshow("Original Video", frame)

    
    cv2.imshow("Motion Detection", motion)

    prev_gray = gray

   
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()