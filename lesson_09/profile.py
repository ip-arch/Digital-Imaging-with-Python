# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
 
cap = cv2.VideoCapture("../common/movie.mp4")
if not cap.isOpened():
    print("動画を開けません")
    exit()
 
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print(f"{width}x{height}, {fps:.1f} fps, {count} フレーム")
print(f"再生時間: 約{count / fps:.1f} 秒")
ret, frame = cap.read()
print(frame.shape, frame.dtype)
