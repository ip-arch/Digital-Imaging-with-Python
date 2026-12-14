# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
 
img = cv2.imread("../common/sample.jpg")
gray = cv2.imread("../common/sample.jpg", cv2.IMREAD_GRAYSCALE)
 
print(img.shape, img.ndim, img.dtype)
print(gray.shape, gray.ndim, gray.dtype)
print(img.size)
