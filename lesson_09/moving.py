# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
 
cap = cv2.VideoCapture("../common/movie.mp4")
ret, prev = cap.read()
prev_gray = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)
prev_gray = cv2.GaussianBlur(prev_gray, (21, 21), 0)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
 
while True:
    ret, frame = cap.read()
    if not ret:
        break
 
    # 1. グレースケール変換と平滑化
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)
 
    # 2. 前のフレームとの差の絶対値
    diff = cv2.absdiff(prev_gray, gray)
 
    # 3. 二値化と膨張
    _, mask = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
    mask = cv2.dilate(mask, kernel, iterations=2)
 
    # 4. 輪郭抽出（小さな領域は無視する）
    contours, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    for c in contours:
        if cv2.contourArea(c) < 500:
            continue
        x, y, w, h = cv2.boundingRect(c)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
 
    mask_bgr = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
    frame_small = cv2.resize(frame, None, fx=0.25, fy=0.25)
    result_small = cv2.resize(mask_bgr, None, fx=0.25, fy=0.25)
    combined = np.hstack([frame_small, result_small])
    cv2.imshow("Motion/Mask", combined)
#    cv2.imshow("Motion", frame)
#    cv2.imshow("Mask", mask)
 
    prev_gray = gray
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break
 
cap.release()
cv2.destroyAllWindows()
