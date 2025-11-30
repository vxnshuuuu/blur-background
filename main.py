import cv2
import numpy as np

capture = cv2.VideoCapture(0)
face = cv2.CascadeClassifier('default_frontal_face.xml')

while True:
    success, img = capture.read()
    if not success:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face.detectMultiScale(gray, 1.2, 4)

    # Blur whole background
    blurred_bg = cv2.GaussianBlur(img, (91, 91), 0)
    output = blurred_bg.copy()

    for (x, y, w, h) in faces:

        # Create a mask the same size as the image
        mask = np.zeros(img.shape[:2], dtype=np.uint8)

        # Draw a filled ellipse around the face
        center = (x + w//2, y + h//2)
        axes = (int(w*0.6), int(h*0.8))  # "oval" shape
        cv2.ellipse(mask, center, axes, 0, 0, 360, 255, -1)

        # Feather/soften the mask edges
        mask = cv2.GaussianBlur(mask, (51, 51), 0)

        # Normalize mask to 0–1 floating point
        mask_f = mask / 255.0
        mask_f = cv2.merge([mask_f, mask_f, mask_f])

        # Blend (smooth transition between clear face + blurred background)
        output = (img * mask_f + blurred_bg * (1 - mask_f)).astype(np.uint8)

    if len(faces) == 0:
        cv2.putText(output, 'No Face Found!', (20, 50),
                    cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow('Smooth Background Blur', output)

    if cv2.waitKey(1) & 0xff == ord('q'):
        break

capture.release()
cv2.destroyAllWindows()
