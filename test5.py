import cv2 as cv
import numpy as np
img = cv.imread("c.png")
img1 = cv.cvtColor(img,cv.COLOR_BGR2GRAY)#转灰度图
ret,img2 = cv.threshold(img1,100,255,cv.THRESH_BINARY)#二值化
contours,hierarchy = cv.findContours(img2,cv.RETR_TREE,cv.CHAIN_APPROX_SIMPLE)
#寻找轮廓
cv.drawContours(img,contours,-1,(0,255,0),3)#绘制轮廓
cv.imshow("image",img)
cv.imshow("image1",img1)
cv.waitKey(0)
cv.destroyAllWindows()
#注意会修改原图像
