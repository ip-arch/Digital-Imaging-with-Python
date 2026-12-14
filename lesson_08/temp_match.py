# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
img = cv2.imread("../common/search.png")
template = cv2.imread("../common/template.png")
result = cv2.matchTemplate(
    img,
    template,
    cv2.TM_CCOEFF_NORMED
)
min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
print("Maximum similarity:", max_val)
print("Location:", max_loc)
print(result.shape, result.dtype)
vis = cv2.normalize(result, None, 0, 255, cv2.NORM_MINMAX, cv2.CV_8U)
cv2.imshow("Result map", cv2.applyColorMap(vis, cv2.COLORMAP_JET))
cv2.waitKey(0)
h, w = template.shape[:2]
result_img = img.copy()
cv2.rectangle(
    result_img,
    max_loc,
    (max_loc[0] + w - 1, max_loc[1] + h - 1),
    (0, 0, 255),
    2
)
cv2.imshow("Search", img)
cv2.imshow("Template", template)
cv2.imshow("Result", result_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
threasholds = np.arange(0.5,1.0,0.1)
for th in threasholds:
    print(f"閾値 {th:.1f}")
    local_max = cv2.dilate(result, np.ones((h, w), np.uint8))  # テンプレート大の近傍
    ys, xs = np.where((result >= th) & (result == local_max))   # (y, x) の順に注意
    for x, y in zip(xs, ys):
        cv2.rectangle(result_img, (x, y), (x + w, y + h), (0, 0, 255), 2)
    print("検出数:", len(xs))
