# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
a = np.array(
    [[10,10,10,10],
     [10,90,80,10],
     [10,85,95,10],
     [10,10,10,10]],
    np.float32)
t = np.array(
    [[90,80],
     [85,95]],
    np.float32)
print(cv2.matchTemplate(a, t, cv2.TM_SQDIFF))
