# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from common import show

img = cv2.imread("../common/cat.jpg")
if img is None:
    raise FileNotFoundError("画像が読み込めません")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray,(5,5),0)
crop = lambda im: cv2.resize(im[200:1000, 1500:2300], None, fx=3, fy=3,
                             interpolation=cv2.INTER_NEAREST)
zoomed_gray = crop(gray)
zoomed_blur = crop(blur)
show.show_hist(zoomed_gray,zoomed_blur, orig_label="Original", conv_label="Blur")
