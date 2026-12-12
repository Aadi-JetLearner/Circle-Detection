import cv2
import os

import numpy as np
img_1 = cv2.imread(r"C:\Users\vijay\OneDrive\Desktop\OPEN CV\Save_IMG'S\circles-divided-monochrome-blue-segments-to-isolated-white-background-pie-chart-statistics-infographic-examples-230815625.webp")
img_resized_1 = cv2.resize(img_1, (830,325))
cv2.imshow("Title", img_resized_1)
cv2.waitKey(0)
Img2 = cv2.cvtColor(img_resized_1,cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale",Img2)
cv2.waitKey(0)
Img_f = cv2.GaussianBlur(Img2,(3,3),0)
cv2.imshow("Title",Img_f)
cv2.waitKey(0)
Img_fi = cv2.HoughCircles(Img_f, cv2.HOUGH_GRADIENT, 1, 40, param1= 10, param2= 30, minRadius= 4, maxRadius= 50)
print(Img_fi)

Img_3 = np.uint16(np.around(Img_fi))
print(Img_3)
L = Img_3[0]
print(L)
for i in L:
    x = i[0]
    y = i[1]
    r = i[2]
    Circle = cv2.circle(img_resized_1,(x,y),r,(200,100,200),3)
    cv2.imshow("Title",Circle)
    cv2.waitKey(0) 


