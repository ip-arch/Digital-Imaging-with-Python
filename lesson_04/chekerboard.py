# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
cb = (np.indices((8, 8)).sum(axis=0) % 2 * 255).astype(np.uint8)  # 市松模様
print(cb)
input()
print(cv2.blur(cb, (3, 3)))
input()
print(cv2.GaussianBlur(cb,(3,3),0))
input()
print(cv2.medianBlur(cb,3))
      
