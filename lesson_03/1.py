# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
import matplotlib.pyplot as plt
def hist(gray):
    hist = cv2.calcHist(    [gray],    [0],    None,    [256],    [0, 256])
    plt.plot(hist)
    plt.xlabel("Pixel Value")
    plt.ylabel("Number of Pixels")
    plt.title("Histogram")
    plt.show()
img = cv2.imread("../common/cat.jpg")
if img is None:
    print("画像が読めません")
    quit()
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hist(gray)
def adjust(gray, alpha=1.0, beta=0):
    out = alpha * gray.astype(np.float32) + beta
    return np.clip(out, 0, 255).astype(np.uint8)
bright = adjust(gray, alpha=1.0, beta=50)
cv2.imshow("Original", gray)
cv2.imshow("Bright", bright)
hist(bright)
cv2.waitKey(0)
cv2.destroyAllWindows()
def adj_contrast(gray, alpha=1.0):
    m = gray.mean()
    return np.clip(alpha * (gray.astype(np.float32) - m) + m, 0, 255).astype(np.uint8)
 
high_contrast = adj_contrast(    gray,    alpha=1.5)
low_contrast = adj_contrast(    gray,    alpha=0.5)
cv2.imshow("Original", gray)
cv2.imshow("High Contrast", high_contrast)
cv2.imshow("Low Contrast", low_contrast)
hist(high_contrast)
hist(low_contrast)
cv2.waitKey(0)
cv2.destroyAllWindows()
