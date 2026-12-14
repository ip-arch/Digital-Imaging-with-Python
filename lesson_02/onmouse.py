# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
 
img = cv2.imread("../common/sample.jpg")
def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        b, g, r = img[y, x]
        print(f"(x={x}, y={y})  B={b} G={g} R={r}")
 
cv2.imshow("image", img)
cv2.setMouseCallback("image", on_mouse)
cv2.waitKey(0)
cv2.destroyAllWindows()
