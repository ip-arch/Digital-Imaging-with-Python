# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
 
cap = cv2.VideoCapture("../common/movie.mp4")
fps = cap.get(cv2.CAP_PROP_FPS)
delay = int(1000 / fps)
n = 0
def process(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edge = cv2.Canny(blur, 100, 200)
    return edge
 
while True:
    ret, frame = cap.read()
    if not ret:
        break
    result = process(frame)
    result_bgr = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)
    frame_small = cv2.resize(frame, None, fx=0.25, fy=0.25)
    result_small = cv2.resize(result_bgr, None, fx=0.25, fy=0.25)
    combined = np.hstack([frame_small, result_small])
    cv2.imshow("Compare", combined)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
 
