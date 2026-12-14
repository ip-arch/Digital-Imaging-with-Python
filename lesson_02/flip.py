# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
 
img = cv2.imread("../common/sample.jpg")
flip_lr = img[:, ::-1]
flip_ud = img[::-1, :]
small = img[::4, ::4]
print(img.shape, small.shape)
 
cv2.imshow("flip", flip_ud)
cv2.waitKey(0)
cv2.destroyAllWindows()
