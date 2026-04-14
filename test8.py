import cv2 as cv
import numpy as np

img1 = cv.imread("6.jpg")
def dobinaryzation(img):
    gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
    blur = cv.GaussianBlur(gray,(5,5),0)
    ret,binary = cv.threshold(blur,0,255,cv.THRESH_BINARY+cv.THRESH_OTSU)
    return binary
img2 = dobinaryzation(img1)
canny = cv.Canny(img2,100,200)
kernel = np.ones((5,19),np.uint8)
closingimg = cv.morphologyEx(canny,cv.MORPH_CLOSE,kernel)
openingimg = cv.morphologyEx(closingimg,cv.MORPH_OPEN,kernel)
kernel2 = np.ones((11,5),np.uint8) 
openingimg2 = cv.morphologyEx(openingimg,cv.MORPH_OPEN,kernel2)
 
imshow3 = cv.imshow("openingimg",openingimg)
imshow = cv.imshow("canny",canny)
imshow2 = cv.imshow("closingimg",closingimg)
imshow4 = cv.imshow("img1",openingimg2)
cv.waitKey(0)
cv.destroyAllWindows()
