import cv2 as cv
import numpy as np
import math
img = cv.cvtColor(cv.imread("c.png"),cv.COLOR_BGR2GRAY)
h,w = img.shape[:2]
new_img = np.zeros((h,w),np.uint8)
for i in range(h):
    for j in range(w):
        new_img[i][j] = 1.0*(math.log(1.0+img[i][j]))

new_img = cv.normalize(new_img,new_img,0,255,cv.NORM_MINMAX)
cv.imshow("image",new_img)
cv.waitKey(0)
cv.destroyAllWindows()