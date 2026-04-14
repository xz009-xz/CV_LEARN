import cv2 as cv
import numpy as np
img = cv.imread("c.png")
img1 = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
img2 = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
img4 = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
#灰度的线性变化1
def img_linear_transform(img,alpha,beta):
    new_img = np.clip((img*alpha+beta),0,255).astype(np.uint8)
    return new_img
alpha = 1.5
beta = 0 
img3 = img_linear_transform(img1,alpha,beta)
#灰度的线性变化2
out1 = 1.5*img2
out1[out1>255] = 255
out1 = np.around(out1)
out1 = out1.astype(np.uint8)
#灰度线性分段变化
h,w = img4.shape[:2]
out2 = np.zeros(img4.shape,np.uint8)
for i in range(h):
    for j in range(w):
        a = img4[i][j]
        if a < 50:
            out2[i][j] = a*0.5
        elif a < 150:
            out2[i][j] = a*3.6-154
        else:
            out2[i][j] = 0.238*a+194
out2 = np.around(out2)
out2 = out2.astype(np.uint8)
#对比 
cv.imshow("out1",out1)
cv.imshow("img3",img3)
cv.imshow("out2",out2)
cv.waitKey(0)
cv.destroyAllWindows()