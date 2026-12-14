# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
 
img = cv2.imread("../common/sample.jpg")
roi = img[50:250, 200:500]
print(roi.shape)              # (200, 300, 3)
 
cv2.imshow("ROI", roi)
cv2.waitKey(0)
cv2.destroyAllWindows()
