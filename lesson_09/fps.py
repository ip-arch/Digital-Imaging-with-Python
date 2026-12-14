# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
import time
def process(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edge = cv2.Canny(blur, 100, 200)
    return edge
start = time.perf_counter()
frames = 0
cap = cv2.VideoCapture("../common/movie.mp4")
while True:
    ret, frame = cap.read()
    if not ret:
        break
    result = process(frame)
    frames += 1
    elapsed = time.perf_counter() - start
    fps_now = frames / elapsed
    out = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)
    cv2.putText(out, f"{fps_now:.1f} fps", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    out_small = cv2.resize(out, None, fx=0.5, fy=0.5)
    cv2.imshow("Result", out_small)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
