import cv2 as cv
import numpy as np

def gray_value_change(img):
    max_val = float(img.max())
    min_val = float(img.min())
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            img[i][j] = int(255/(max_val-min_val)*(img[i][j]-min_val))
    return img

def binary(img):
    blur = cv.GaussianBlur(img,(5,5),0)
    retval,binary_1 = cv.threshold(blur,0,255,cv.THRESH_BINARY+cv.THRESH_OTSU)
    binary_2 = cv.adaptiveThreshold(blur,255,cv.ADAPTIVE_THRESH_GAUSSIAN_C,cv.THRESH_BINARY,11,2)
    binary_img =cv.bitwise_and(binary_1,binary_2) 
    return binary_img

def contour_processing(contour):
    x,y = [],[]
    for c in contour:
        x.append(c[0][0])
        y.append(c[0][1])
    return (min(x),min(y),max(x),max(y))
def should_enhance_image(gray_img, threshold_std=25, threshold_entropy=6.5):
    contrast = np.std(gray_img)
    hist = cv.calcHist([gray_img], [0], None, [256], [0, 256])
    hist = hist / hist.sum()  
    entropy = -np.sum(hist * np.log2(hist + 1e-8))  
    bright = np.sum(gray_img > 200) / gray_img.size
    dark = np.sum(gray_img < 50) / gray_img.size    
    needs_enhancement = (
        contrast < threshold_std or          
        entropy < threshold_entropy or       
        abs(bright - dark) < 0.1  
    )
    return needs_enhancement
def adaptive_bright_dark_change(gray_img):
    gray_img2 = gray_value_change(gray_img)
    if not should_enhance_image(gray_img2):
        print("图像质量良好，跳过形态学增强")
        return gray_img2
    print("图像需要增强，进行形态学操作")
    height, width = gray_img2.shape
    kernel_size = max(3, min(height, width) // 50) 
    kernel_size = kernel_size if kernel_size % 2 == 1 else kernel_size + 1 
    kernel = cv.getStructuringElement(cv.MORPH_RECT, (kernel_size, kernel_size))
    hist = cv.calcHist([gray_img2], [0], None, [256], [0, 256])
    bright_num = np.sum(hist[200:])
    dark_num = np.sum(hist[:50])
    if bright_num > dark_num:
        blackhat = cv.morphologyEx(gray_img2, cv.MORPH_BLACKHAT, kernel)
        gray_img3 = cv.subtract(gray_img2, blackhat)
    else:
        tophat = cv.morphologyEx(gray_img2, cv.MORPH_TOPHAT, kernel)
        gray_img3 = cv.add(gray_img2, tophat)
    return gray_img3
def license_search(img,afterimg):
    contours,hierarchy= cv.findContours(img,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)
    block = []
   
    for contour in contours:
        d = contour_processing(contour)
        s = (d[2]-d[0])*(d[3]-d[1])
        block.append([d,s])    
    block = sorted(block,key=lambda b:b[1])[-3:]
    maxweight,maxindex = 0,-1
    for i in range(len(block)):
        d = block[i][0]
        y1, y2 = max(0, d[1]), min(afterimg.shape[0], d[3])
        x1, x2 = max(0, d[0]), min(afterimg.shape[1], d[2])
        if y2 <= y1 or x2 <= x1:
            continue
        x_region = afterimg[y1:y2, x1:x2]
        hsv = cv.cvtColor(x_region,cv.COLOR_BGR2HSV)
        lower_blue = np.array([100,43,46])
        upper_blue = np.array([124,255,255])
        mask = cv.inRange(hsv,lower_blue,upper_blue)
        w1 = cv.countNonZero(mask)
        
        if w1>maxweight:
            maxweight = w1
            maxindex = i
    return block[maxindex][0]

def img_yu_chu_li(img):
    gray_img = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
    gray_img = adaptive_bright_dark_change(gray_img)
    r = 8
    kernel_size = 17 
    kindler = np.zeros((kernel_size, kernel_size), np.uint8)
    center = (kernel_size // 2, kernel_size // 2)
    cv.circle(kindler, center, r, 1, -1)
    k_img = cv.morphologyEx(gray_img,cv.MORPH_CLOSE,kindler)
    cha_img = cv.absdiff(k_img,gray_img)
    cha_img2 = binary(cha_img)
    canny = cv.Canny(cha_img2,50,150)
    kernel = np.ones((5,19),np.uint8)
    closingimg = cv.morphologyEx(canny,cv.MORPH_CLOSE,kernel)
    openingimg = cv.morphologyEx(closingimg,cv.MORPH_OPEN,kernel)
    kernel2 = np.ones((19,5),np.uint8)
    openingimg2 = cv.morphologyEx(openingimg,cv.MORPH_OPEN,kernel2)
    kernel3 = np.ones((5,23),np.uint8)
    openingimg3= cv.morphologyEx(openingimg2,cv.MORPH_CLOSE,kernel3)
    rect = license_search(openingimg3,img)
    return rect,openingimg2

def license_cut(afterimg,rect):
    rect_copy = (rect[0],rect[1],rect[2]-rect[0], rect[3]-rect[1])
    mask = np.zeros(afterimg.shape[:2],np.uint8)
    bgdModel = np.zeros((1,65),np.float64)
    fgdModel = np.zeros((1,65),np.float64)
    cv.grabCut(afterimg,mask,rect_copy,bgdModel,fgdModel,10,cv.GC_INIT_WITH_RECT)
    mask2 = np.where((mask==2)|(mask==0),0,1).astype('uint8')
    img = afterimg*mask2[:,:,np.newaxis]
    return img

img = cv.imread("1.jpg")
rect,afterimg = img_yu_chu_li(img)
cutimg = license_cut(img,rect)
cv.imshow("cutimg",cutimg)
cv.imshow("afterimg",afterimg)
cv.waitKey(0)
cv.destroyAllWindows()