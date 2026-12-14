# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
img = cv2.imread("../common/sample.jpg")
if img is None:
    print("画像を読み込めませんでした")
else:
    print("画像を読み込みました")
print(img.shape)
print(img.dtype)
