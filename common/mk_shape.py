# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
img = np.full((300, 500, 3), 255, np.uint8)
K = (0, 0, 0); W = (255, 255, 255)
cv2.circle(img, (80, 80), 50, K, -1)
cv2.rectangle(img, (180, 40), (300, 120), K, -1)
cv2.fillPoly(img, [np.array([[380,120],[430,30],[480,120]])], K)
cv2.fillPoly(img, [np.array([[40,180],[90,180],[90,250],[160,250],[160,280],[40,280]])], K)
cv2.circle(img, (280, 230), 50, K, -1)      # C字
cv2.circle(img, (280, 230), 30, W, -1)
cv2.rectangle(img, (280, 215), (340, 245), W, -1)
rng = np.random.default_rng(0)
for _ in range(15):                          # ノイズ点
    cv2.circle(img, (int(rng.integers(0, 500)), int(rng.integers(0, 300))), 1, K, -1)
cv2.imwrite("shapes.png", img)
