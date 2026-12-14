# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def iou(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    ow = max(0, min(ax + aw, bx + bw) - max(ax, bx))
    oh = max(0, min(ay + ah, by + bh) - max(ay, by))
    inter = ow * oh
    return inter / (aw * ah + bw * bh - inter)
 
print(iou((100, 100, 80, 80), (110, 105, 80, 80)))
