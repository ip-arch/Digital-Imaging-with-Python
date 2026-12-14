# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
img = cv2.imread("../common/shapes.png")
x, y, w, h = cv2.selectROI("Select template", img)   # ドラッグしてEnter
cv2.destroyAllWindows()
if w > 0 and h > 0:
    cv2.imwrite("template.png", img[y:y+h, x:x+w])
