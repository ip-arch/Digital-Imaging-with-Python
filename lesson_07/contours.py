# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import cv2

from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from common import show

img = cv2.imread("../common/bird.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, binary = cv2.threshold(
    gray, 128, 255, cv2.THRESH_BINARY_INV
)
contours, hierarchy = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)
result = img.copy()
cv2.drawContours(
    result,
    contours,
    -1,
    (0, 0, 255),
    2
)
show.show_two(
    img,
    result,
    orig_label="Original",
    conv_label="Contours"
)
print("Number of items", len(contours))
for contour in contours:
    area = cv2.contourArea(contour)
    print("Area:", area)
    x, y, w, h = cv2.boundingRect(contour)
    print("Position:", x, y)
    print("Width:", w)
    print("Height:", h)
result = img.copy()
for i, contour in enumerate(contours):
    x, y, w, h = cv2.boundingRect(contour)
    cv2.rectangle(
        result,
        (x, y),
        (x + w - 1, y + h - 1),
        (0, 0, 255),
        2
    )
    cv2.putText(
        img=result,
        text=str(i),                 # 描画する文字列（番号）
        org=(x, y - 5),              # テキストの左下座標（枠の少し上）
        fontFace=cv2.FONT_HERSHEY_SIMPLEX,
        fontScale=0.8,
        color=(0, 0, 255),           # 文字色（BGR形式で赤）
        thickness=2
    )
cv2.imshow("Bounding Rectangles", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
for contour in contours:
    M = cv2.moments(contour)
    if M["m00"] != 0:
        cx = int(M["m10"] / M["m00"]+0.5)
        cy = int(M["m01"] / M["m00"]+0.5)
        print("Centroid:", cx, cy)
        cv2.circle(
            result,
            (cx, cy),
            5,
            (0, 0, 255),
            -1
        )
cv2.imshow("Centroid", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
result = img.copy()
for i, contour in enumerate(contours):
    if cv2.contourArea(contour) < 100:      # ノイズを除外
        continue
    x, y, w, h = cv2.boundingRect(contour)
    M = cv2.moments(contour)
    cx = M["m10"] / M["m00"]                # 重心
    cy = M["m01"] / M["m00"]
    bx = x + w / 2                          # 外接矩形の中心
    by = y + h / 2
    cv2.rectangle(result, (x, y), (x + w, y + h), (0, 255, 0), 1)
    cv2.circle(result, (int(cx), int(cy)), 5, (0, 0, 255), -1)   # 重心：赤
    cv2.circle(result, (int(bx), int(by)), 5, (255, 255, 0), -1)   # 矩形の中心：シアン
    print(f"{i}: 重心=({cx:.1f}, {cy:.1f}) 矩形中心=({bx:.1f}, {by:.1f}) "
          f"差=({cx - bx:.1f}, {cy - by:.1f})")
cv2.imshow("Centroid vs Bounding Box Center", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
