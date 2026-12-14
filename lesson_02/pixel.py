# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
 
img = cv2.imread("../common/sample.jpg")
pixel = img[100, 100]
print(pixel)                  # [120  80 200] のような [B G R]
print(img[100, 100, 2])       # R の値だけ
 
img[100, 100] = (0, 0, 255)   # 1画素を赤にする
cv2.imshow("image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
