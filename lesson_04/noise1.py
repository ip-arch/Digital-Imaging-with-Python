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

from common import noise_img

def adjust(gray, alpha=1.0, beta=0):
    out = alpha * gray.astype(np.float32) + beta
    return np.clip(out, 0, 255).astype(np.uint8)
img = cv2.imread("../common/cat.jpg")
if img is None:
    raise FileNotFoundError("画像が読み込めません")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
conv = noise_img.gauss_noise(gray)
show.show_hist(gray,conv, orig_label="Original", conv_label="Noised")
