# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
a = np.array([[20,20,20,20,20],
              [20,20,20,20,20],
              [20,20,20,200,200],
              [20,20,20,200,200],
              [20,20,20,200,200]], dtype=np.uint8)
gx = cv2.Sobel(a, cv2.CV_64F, 1, 0, ksize=3)
gy = cv2.Sobel(a, cv2.CV_64F, 0, 1, ksize=3)
print(gx[2,2], gy[2,2])
