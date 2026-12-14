# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
 
cap = cv2.VideoCapture("../common/movie.mp4")
fps = cap.get(cv2.CAP_PROP_FPS)
delay = int(1000 / fps)
n = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    n += 1
    cv2.imshow("Video", frame)
 
    key = cv2.waitKey(delay) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        cv2.imwrite(f"frame_{n:04d}.png", frame)
    elif key == ord(' '):
        cv2.waitKey(0)
cap.release()
cv2.destroyAllWindows()
