# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
 
a = np.array([
    [  0,  64, 128, 192],
    [ 64, 128, 192, 255],
    [128, 192, 255, 192],
    [192, 255, 192, 128],
], dtype=np.uint8)
print(a.shape, a.dtype, a.ndim)
 
big = cv2.resize(a, None, fx=60, fy=60, interpolation=cv2.INTER_NEAREST)
cv2.imshow("tiny", big)
cv2.waitKey(0)
cv2.destroyAllWindows()
