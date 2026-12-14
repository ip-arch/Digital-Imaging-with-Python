# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np
rng = np.random.default_rng(0)   # 乱数の種を固定すると結果が再現できる

# ガウスノイズ
def gauss_noise(gray):
    noise = rng.normal(0, 20, gray.shape)
    return np.clip(gray.astype(np.float32) + noise, 0, 255).astype(np.uint8)

# ごま塩ノイズ

def salt_noise(gray):
    sp = gray.copy()
    r = rng.random(gray.shape)
    sp[r < 0.02] = 0
    sp[r > 0.98] = 255
    return sp
