# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
 
img = cv2.imread("../common/sample.jpg")
roi = img[100:200, 100:200]
roi[:] = (0, 0, 255)
 
cv2.imshow("img", img)
print(np.shares_memory(img, roi))
cv2.waitKey(0)
cv2.destroyAllWindows()
