# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import numpy as np
a = np.arange(25).reshape(5, 5)
print(a[1, 3])
print(a[1:3, 2:5])
print(a[:2])
print(a[::2, ::2])
print(a[:, ::-1][0])
