# 数据读取
import cv2
import numpy as np
img = cv2.imread('test.jpg')
print(img.shape)  # 输出图像的尺寸
print(img.dtype)  # 输出图像的数据类型
print(img)        # 输出图像的像素值
# 数据显示
cv2.imshow('Image', img)  # 显示图像
while True:
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()  # 关闭窗口 


