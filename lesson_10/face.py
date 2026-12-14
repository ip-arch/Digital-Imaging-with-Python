# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import os
import cv2

print(cv2.__version__)
model_path = "../common/face_detection_yunet_2026may.onnx"
if not os.path.exists(model_path):
    print("モデルファイルが見つかりません:", model_path)
    exit()
detector = cv2.FaceDetectorYN.create(
    model_path,
    "",
    (320, 320),
    score_threshold=0.8,
    nms_threshold=0.3,
    top_k=5000,
)
img = cv2.imread("../common/face.jpg")
ih, iw = img.shape[:2]
detector.setInputSize((iw, ih))
_, faces = detector.detect(img)

if faces is None:
    faces = []
print("検出された顔の数:", len(faces))
result = img.copy()
for i, face in enumerate(faces):
    x, y, fw, fh = map(int, face[:4])
    score = face[14]
    print(f"{i}: x={x} y={y} w={fw} h={fh} score={score:.2f}")
for face in faces:
    x, y, fw, fh = map(int, face[:4])
    score = face[14]
    cv2.rectangle(result, (x, y), (x + fw, y + fh), (0, 255, 0), 2)
    cv2.putText(result, f"{score:.2f}", (x, max(y - 5, 15)),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    for px, py in face[4:14].reshape(5, 2):
        cv2.circle(result, (int(px), int(py)), 3, (0, 0, 255), -1)
 
cv2.putText(result, f"faces: {len(faces)}", (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
img_small = cv2.resize(img, None, fx=0.25, fy=0.25)
result_small = cv2.resize(result, None, fx=0.25, fy=0.25)
cv2.imshow("Original", img_small)
cv2.imshow("Face Detection", result_small)
cv2.waitKey(0)
cv2.destroyAllWindows()
for t in [0.3, 0.6, 0.8, 0.9]:
    detector.setScoreThreshold(t)
    _, faces = detector.detect(img)
    n = 0 if faces is None else len(faces)
    print(f"score_threshold={t}: {n} 個")
mosaic = img.copy()
for face in faces:
    x, y, fw, fh = map(int, face[:4])
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + fw, iw), min(y + fh, ih)
    if x1 <= x0 or y1 <= y0:
        continue
    roi = mosaic[y0:y1, x0:x1]
    sw = max(1, (x1 - x0) // 10)
    sh = max(1, (y1 - y0) // 10)
    small = cv2.resize(roi, (sw, sh))
    mosaic[y0:y1, x0:x1] = cv2.resize(
        small, (x1 - x0, y1 - y0), interpolation=cv2.INTER_NEAREST
    )
mosaic_small = cv2.resize(mosaic, None, fx=0.5, fy=0.5)
cv2.imshow("Mosaic", mosaic_small)
cv2.waitKey(0)
cv2.destroyAllWindows()
import math
 
for face in faces:
    lm = face[4:14].reshape(5, 2)
    right_eye, left_eye = lm[0], lm[1]
    dx = left_eye[0] - right_eye[0]
    dy = left_eye[1] - right_eye[1]
    angle = math.degrees(math.atan2(dy, dx))
    print(f"顔の傾き: {angle:.1f} 度")
