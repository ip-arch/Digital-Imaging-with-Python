# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import numpy as np
grad = np.tile(np.arange(256, dtype=np.uint8), (100, 1))
print(grad.shape)
 
cv2.imshow("gradient", grad)
cv2.waitKey(0)
cv2.destroyAllWindows()
