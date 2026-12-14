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
sobel_x = cv2.Sobel(
    gray_c, cv2.CV_64F, 1, 0, ksize=3
)
sobel_y = cv2.Sobel(
    gray_c, cv2.CV_64F, 0, 1, ksize=3
)
edge_x = cv2.convertScaleAbs(sobel_x)
edge_y = cv2.convertScaleAbs(sobel_y)
show.show_two(edge_x, edge_y, orig_label="Sobel X", conv_label="Sobel Y")
import numpy as np
magnitude = np.sqrt(sobel_x**2 + sobel_y**2)
edge = cv2.convertScaleAbs(magnitude)
show.show_two(gray_c, edge, orig_label="Original", conv_label="Sobel Magnitude")
cv2.waitKey(0)
cv2.destroyAllWindows()
