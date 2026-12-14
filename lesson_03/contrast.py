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

def adj_contrast(gray, alpha=1.0):
   m = gray.mean()
   return np.clip(alpha * (gray.astype(np.float32) - m) + m, 0, 255).astype(np.uint8)
img = cv2.imread("../common/cat.jpg")
if img is None:
    raise FileNotFoundError("画像が読み込めません")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
high_contrast = adj_contrast(    gray,    alpha=1.5)
low_contrast = adj_contrast(    gray,    alpha=0.5)
show.show_hist(gray,high_contrast, orig_label="Original", conv_label="High Contrast")
show.show_hist(gray,low_contrast, orig_label="Original", conv_label="Low Contrast")
