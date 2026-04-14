import cv2 as cv
import numpy as np
img = cv.imread("a.png")
#print(img.shape)
img1 = cv.rectangle(img,(100,100),(300,300),(0,255,0),-1)
img2 = cv.circle(img,(10,10),10,255,-1)
cv.imshow("image",img2)
cv.imwrite("b.png",img1)
cv.imshow("image",img1)
cv.waitKey(0)
cv.destroyAllWindows()