
import cv2
import numpy as np
img = cv2.imread("a.png")  
a = int(input("请输入左上角横坐标"))
b = int(input("请输入左上角纵坐标"))
c = int(input("请输入右下角横坐标"))
d = int(input("请输入右下角纵坐标"))    
c_img = img[b:d,a:c]
hsv_img = cv2.cvtColor(c_img,cv2.COLOR_BGR2HSV) # 颜色转换为HSV模式
a_hsv_img = hsv_img.mean(axis=(0,1))   
color_ranges = [
          ('黑', [0, 0, 0], [180, 255, 46]),
          ('灰', [0, 0, 46], [180, 43, 220]),
          ('白', [0, 0, 221], [180, 30, 255]),
          ('红', [0, 43, 46], [10, 255, 255]),
          ('红', [156, 43, 46], [180, 255, 255]),
          ('橙', [11, 43, 46], [25, 255, 255]),
          ('黄', [26, 43, 46], [34, 255, 255]),
          ('绿', [35, 43, 46], [77, 255, 255]),
          ('青', [78, 43, 46], [99, 255, 255]),
          ('蓝', [100, 43, 46], [124, 255, 255]),
          ('紫', [125, 43, 46], [155, 255, 255])
      ]
for name,lower,up in color_ranges:
    if lower[0]<=a_hsv_img[0]<=up[0]and lower[1]<=a_hsv_img[1]<=up[1] and lower[2]<=a_hsv_img[2]<=up[2]:
        color_name = name
        break
print("颜色：",color_name)