import cv2 as cv
import numpy as np
def gray_value_change(img):
    max_val = float(img.max())
    min_val = float(img.min())
    if max_val == min_val:
        return img
    new_img = np.zeros_like(img, dtype=np.uint8)
    
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            new_img[i][j] = int(255/(max_val-min_val)*(img[i][j]-min_val))
    
    return new_img

def binary(img):
    if len(img.shape) == 3:  # 彩色图像有3个通道
        gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    else:  
        gray = img
    
    blur = cv.GaussianBlur(gray, (5,5), 0)
    _, binary_img = cv.threshold(blur, 0, 255, cv.THRESH_BINARY+cv.THRESH_OTSU)
    return binary_img
def bright_dark_change(gray_img):
    gray_img2 = gray_value_change(gray_img)
    kernel = cv.getStructuringElement(cv.MORPH_RECT,(12,12))
    hist = cv.calcHist([gray_img2],[0],None,[256],[0,256])
    bright_num = np.sum(hist[200:])
    dark_num = np.sum(hist[:50])
    if bright_num > dark_num:
        blackhat = cv.morphologyEx(gray_img2,cv.MORPH_BLACKHAT,kernel)
        gray_img3 = cv.subtract(gray_img2,blackhat)
    else:
        brighthat = cv.morphologyEx(gray_img2,cv.MORPH_TOPHAT,kernel)
        gray_img3 = cv.add(gray_img2,brighthat)
    return gray_img3
img = cv.imread("6.jpg")
gray_img = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
gray_img = gray_value_change(gray_img)
#gray_img = bright_dark_change(gray_img)
r = 8
kernel_size = 17 
kindler = np.zeros((kernel_size, kernel_size), np.uint8)
center = (kernel_size // 2, kernel_size // 2)
cv.circle(kindler, center, r, 1, -1)

k_img = cv.morphologyEx(gray_img, cv.MORPH_CLOSE, kindler)
cha_img = cv.absdiff(k_img, gray_img)

cha_img2 = binary(cha_img)
canny = cv.Canny(cha_img2, 50, 150)
kernel = np.ones((5,19),np.uint8)
closingimg = cv.morphologyEx(canny,cv.MORPH_CLOSE,kernel)
#kernel = np.ones((35,19),np.uint8)
#closingimg2 = cv.morphologyEx(closingimg,cv.MORPH_CLOSE,kernel)
openingimg = cv.morphologyEx(closingimg,cv.MORPH_OPEN,kernel)
kernel2 = np.ones((11,5),np.uint8)
openingimg2 = cv.morphologyEx(openingimg,cv.MORPH_OPEN,kernel2)
cv.imshow("gray_img", gray_img)
cv.imshow("k_img", k_img)
cv.imshow("cha_img", cha_img)
cv.imshow("cha_img2", cha_img2)
cv.imshow("canny", canny)
cv.imshow("closingimg2", closingimg)
cv.imshow("openingimg2", openingimg2)
cv.imshow("openingimg", openingimg)
cv.waitKey(0)
cv.destroyAllWindows()