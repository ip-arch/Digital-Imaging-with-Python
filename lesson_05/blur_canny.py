# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from common import show

img = cv2.imread("../common/cat.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
crop = lambda im: cv2.resize(im[200:1000, 1500:2300], None, fx=3, fy=3,
                             interpolation=cv2.INTER_NEAREST)
gray_c = crop(gray)
blur = cv2.GaussianBlur(    gray_c, (5, 5), 0)
edge = cv2.Canny(
    blur, 100, 200
)
show.show_two(gray_c, edge, orig_label="Original", conv_label="Canny")
