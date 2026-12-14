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

img = cv2.imread("../common/pointzero.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
ret, binary = cv2.threshold(    gray, 128, 255, cv2.THRESH_BINARY)
kernel = cv2.getStructuringElement(    cv2.MORPH_RECT, (3, 3))
dilated = cv2.dilate(binary, kernel, iterations=1)
eroded = cv2.erode(binary, kernel, iterations=1)
opened = cv2.morphologyEx(    binary, cv2.MORPH_OPEN, kernel)
closed = cv2.morphologyEx(    binary, cv2.MORPH_CLOSE, kernel)
show.show_two(gray, binary, orig_label="Original", conv_label="Binary")
show.show_two(dilated, eroded, orig_label="Dilated", conv_label="Eroded")
show.show_two(opened, closed, orig_label="Opened", conv_label="Closed")
