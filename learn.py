import cv2 as cv
import numpy as np
'''
img = cv.imread("learn.jpg")
kernel1 = np.ones((5,19),np.uint8)
closingimg = cv.morphologyEx(img,cv.MORPH_CLOSE,kernel1,3)
kernel2 = np.ones((23,5),np.uint8)
openingimg = cv.morphologyEx(closingimg,cv.MORPH_OPEN,kernel2,5)
cv.imshow("img",img)
cv.imshow("closing",closingimg)
cv.imshow("opening",openingimg)
cv.waitKey(0)
cv.destroyAllWindows
'''
cap = cv.VideoCapture(0)
if not cap.isOpened():
    print ("no")
    exit()
while True:
    ret,frame = cap.read()
    cv.imshow('Camera',frame)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv.destroyAllWindows()
        