from PIL import Image, ImageFilter
import numpy as np
import math
import cv2 as cv
kernel = np.array([[-0.5,-1,-0.5],[-1,12,-1],[-0.5,-1,-0.5]],np.float32)/9
img = cv.imread("c.jpg")
convolute = cv.filter2D(img,-1,kernel)
cv.imshow("image",convolute)
cv.waitKey(0)
cv.destroyAllWindows()