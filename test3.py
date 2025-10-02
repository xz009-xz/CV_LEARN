import cv2 as cv
import numpy as np
alpha = 0.3
beta = 80
img_path = "a.png"
img = cv.imread(img_path)
img2 = cv.imread(img_path)
def updateAlpha(x):
    global alpha,img,img2
    alpha = cv.getTrackbarPos('alpha','image')
    alpha = alpha/100
    img = np.uint8(np.clip(alpha * img2 +  beta, 0, 255))#线性变化用于对比度调整
def updateBeta(x):
    global beta,img,img2
    beta = cv.getTrackbarPos('beta','image')
    img = np.uint8(np.clip(alpha * img2 +  beta, 0, 255))
cv.namedWindow('image')
cv.createTrackbar('alpha','image',30,100,updateAlpha)
cv.createTrackbar('beta','image',80,200,updateBeta)
cv.setTrackbarPos('alpha','image',30)
cv.setTrackbarPos('beta','image',80)
while(1):
    cv.imshow('image',img)
    if cv.waitKey(1) == ord('q'):
        break
cv.destroyAllWindows()