# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import cv2
import matplotlib.pyplot as plt

def to_rgb(img):
    # 3次元配列（高さ, 幅, チャンネル）かつ、チャンネル数が3の場合のみBGR→RGB変換
    if img.ndim == 3 and img.shape[2] == 3:
        return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    # グレースケール（2次元）やその他の場合はそのまま返す
    return img

def show_hist(orig, conv, orig_label="", conv_label=""):
    fig, ax = plt.subplots(2, 2, figsize=(10, 6))
    ax[0, 0].imshow(to_rgb(orig), cmap="gray", vmin=0, vmax=255)
    ax[0, 0].set_title(orig_label)
    ax[0, 1].imshow(to_rgb(conv), cmap="gray", vmin=0, vmax=255)
    ax[0, 1].set_title(conv_label)
    ax[1, 0].hist(orig.ravel(), 256, range=[0, 256])
    ax[1, 1].hist(conv.ravel(), 256, range=[0, 256])
    for a in ax[0]:
        a.axis("off")
    plt.tight_layout()
    plt.show(block=False)

def show_hist_one(orig, orig_label=""):
    fig, ax = plt.subplots(1, 2, figsize=(10, 6))
    ax[0].imshow(to_rgb(orig), cmap="gray", vmin=0, vmax=255)
    ax[0].set_title(orig_label)
    ax[1].hist(orig.ravel(), 256, range=[0, 256])
    ax[1].set_title("Histogram")
    ax[0].axis("off")
    plt.tight_layout()
    plt.show(block=False)

def show_two(orig, conv, orig_label="", conv_label=""):
    fig, ax = plt.subplots(1, 2, figsize=(10, 6))
    ax[0].imshow(to_rgb(orig), cmap="gray", vmin=0, vmax=255)
    ax[0].set_title(orig_label)
    ax[1].imshow(to_rgb(conv), cmap="gray", vmin=0, vmax=255)
    ax[1].set_title(conv_label)
    for a in ax:
        a.axis("off")
    plt.tight_layout()
    plt.show(block=False)
