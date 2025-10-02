import cv2 as cv
import numpy as np
img =np.zeros((200,200,3),np.uint8)
def draw_circle(event,x,y,flags,param):
 if event == cv.EVENT_LBUTTONDOWN:
    cv.circle(img,(x,y),100,255,-1)
cv.namedWindow(winname='my_drawing')
cv.setMouseCallback('my_drawing',draw_circle)
while(1):
    cv.imshow('my_drawing',img)
    n = cv.waitKey(5)
    if n == ord('q'):
        break
    elif n == ord('c'):
        cv.imwrite('my_drawing.png',img)
        print("image saved!")
cv.destroyAllWindows()