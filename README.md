# ディジタル画像処理

Digital Image Processing — Lecture Materials

Python と OpenCV を使って、ディジタル画像処理の基礎から応用まで学ぶための教材です。授業ノート（PDF）、サンプルプログラム、演習で使う画像・動画をまとめています。

## 目次

- [授業の構成](#授業の構成)
- [はじめに](#はじめに)
- [フォルダー構成](#フォルダー構成)
- [サンプルプログラムの実行とファイルの場所](#サンプルプログラムの実行とファイルの場所)
- [共通ファイル（common）](#共通ファイルcommon)
- [動作確認済みの環境](#動作確認済みの環境)
- [よくある問題](#よくある問題)
- [注意事項](#注意事項)
- [ライセンスと出典](#ライセンスと出典)

## 授業の構成

| 回 | 内容 | 授業ノート | サンプル |
|---|---|---|---|
|    | 演習環境のインストール | [PDF](<lectures/演習環境のインストール(各自のPC用).pdf>) |  |
|    | 補助モジュール | [PDF](<lectures/補助モジュール.pdf>) | [コード](common/) |
| 01 | ガイダンス・画像処理の概要 | [PDF](<lectures/第1回　ガイダンス・画像処理の概要.pdf>) | [コード](lesson_01/) |
| 02 | 画像と画素の操作 | [PDF](<lectures/第2回　画像と画素の操作.pdf>) | [コード](lesson_02/) |
| 03 | ヒストグラムと画像の明るさ・コントラスト | [PDF](<lectures/第3回　ヒストグラムと画像の明るさ・コントラスト.pdf>) | [コード](lesson_03/) |
| 04 | 画像フィルタと平滑化 | [PDF](<lectures/第4回　画像フィルタと平滑化.pdf>) | [コード](lesson_04/) |
| 05 | エッジ検出 | [PDF](<lectures/第5回　エッジ検出.pdf>) | [コード](lesson_05/) |
| 06 | 二値化とモルフォロジー処理 | [PDF](<lectures/第6回　二値化とモルフォロジー処理.pdf>) | [コード](lesson_06/) |
| 07 | 輪郭抽出と形状の特徴 | [PDF](<lectures/第7回　輪郭抽出と形状の特徴.pdf>) | [コード](lesson_07/) |
| 08 | 画像中のパターン検出（テンプレートマッチング） | [PDF](<lectures/第8回　画像中のパターン検出（テンプレートマッチング）.pdf>) | [コード](lesson_08/) |
| 09 | 動画のフレーム処理 | [PDF](<lectures/第9回　動画のフレーム処理.pdf>) | [コード](lesson_09/) |
| 10 | 物体検出（顔検出） | [PDF](<lectures/第10回　物体検出（顔検出）.pdf>) | [コード](lesson_10/) |
| 11 - 15 | プロジェクト開発・発表 |  |  |

## はじめに

### 1. 教材を入手する

次のいずれかの方法で入手します。

- **授業用ファイル一式（zip）**：[Releases](https://github.com/ip-arch/digital-imaging/releases)から、最新の zip をダウンロードし、**展開してから**使います。zip の中のまま、プログラムを実行しないでください。
- **git でクローンする**：`git clone https://github.com/ip-arch/digital-imaging.git`

顔検出（第10回）で使うモデルファイルは、zip には含まれています。クローンした場合は、[顔検出モデルの入手](#顔検出モデルの入手第10回)を見てください。

### 2. 環境を準備する

Python、OpenCV、NumPy が必要です。インストールの手順は、[授業ノート（演習環境のインストール）](<lectures/補助モジュール.pdf>)を見てください。

インストールできたかどうかは、次のコマンドで確認できます。

```bash
python --version
python -c "import cv2, numpy; print(cv2.__version__, numpy.__version__)"
```

### 3. サンプルプログラムを動かす

1. IDLE を起動し、[File] → [Open...] で、`lesson_01/prog1.py` などを開きます。
2. [Run] → [Run Module]（F5）で実行します。

端末（コマンドプロンプトなど）から実行する場合は、`lesson_XX` フォルダーに移動してから実行してください。

```bash
cd lesson_02
python pixel.py
```

## フォルダー構成

```
.
├── README.md
├── lectures/              授業ノート（PDF）
│   ├── 第1回　ガイダンス・画像処理の概要.pdf
│   ├── 演習環境のインストール(各自のPC用).pdf    演習環境のインストール
│   ├── 補助モジュール.pdf    補助モジュール
│   └── ...
├── common/                各回で共通に使う画像・動画・モデル・補助モジュール
│   ├── sample.jpg
│   ├── movie.mp4
│   └── ...
├── lesson_01/             第1回のサンプルプログラム
├── lesson_02/             第2回のサンプルプログラム
│   ├── pixel.py
│   └── ...
├── ...
└── lesson_10/             第10回のサンプルプログラム
```

## サンプルプログラムの実行とファイルの場所

サンプルプログラムが使う画像や動画は、`common/` フォルダーにまとめてあります。各 `lesson_XX/` のプログラムは、1つ上のフォルダー（`..`）の `common/` を参照します。

```python
import cv2

img = cv2.imread("../common/sample.jpg")
if img is None:
    print("画像を読み込めませんでした")
```

- `..` は、「1つ上のフォルダー」を表します。`lesson_02` から見ると、`../common/sample.jpg` は、`common` フォルダーの `sample.jpg` です。
- プログラムは、そのプログラムがあるフォルダー（`lesson_XX`）を基準にして実行してください。IDLE の [Run Module] で実行する場合は、通常、そのようになります。
- **フォルダーの構造（`common` と `lesson_XX` が同じ階層にあること）を変えないでください。** 変えると、画像を読み込めなくなります。
- プログラムが保存する画像（`cv2.imwrite` で書き出すファイル）は、実行したフォルダー（`lesson_XX`）に作られます。
- 自分の画像を使うときは、`common/` に置いて、`../common/ファイル名` で指定するか、`lesson_XX/` に置いて、ファイル名だけで指定します。

> `os.getcwd()` で、現在の作業フォルダーを確認できます。画像が読み込めないときは、最初に確認してください（[よくある問題](#よくある問題)）。

## 共通ファイル（common）

| ファイル | 使う回 | 内容| 出典・作成者 | ライセンス |
|---|---|---|---|---|
| `sample.jpg` | 第1回・第2回 | 花の近接写真|清水撮影 | CC BY-NC-SA 4.0 |
| `color_chart.png` | 第2回 | 赤・緑・青・白・黒・灰色の四角形を並べたカラーチャート|スクリプトから合成 | CC0 1.0 |
| `bird.jpg` | 第7回 | 鳥の写真|清水撮影 | CC BY-NC-SA 4.0 |
| `fish.jpg` | 第8回 | 魚の写真|清水撮影(油壷マリンパーク) | CC BY-NC-SA 4.0 |
| `shapes.png` | 第7回 | 図形の画像|スクリプトから合成 |  CC0 1.0 |
| `template.png` | 第8回 | テンプレートマッチング用の画像 | `shapes.png`の切り出し画像 |  CC0 1.0 |
| `template_fish.png` | 第8回 | テンプレートマッチング用の画像 | `fish.jpg`の切り出し画像 |  CC BY-NC-SA 4.0 |
| `movie.mp4` | 第9回 | 動画のフレーム処理用の動画|清水撮影 | CC BY-NC-SA 4.0 |
| `face.jpg` | 第10回 | 顔検出用の絵画 | ルノワール《ムーラン・ド・ラ・ギャレット》（*Bal du moulin de la Galette*、1876年、オルセー美術館）。取得元：[Wikipedia（Wikimedia Commons）のファイルページ](https://ja.wikipedia.org/wiki/%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB:Pierre-Auguste_Renoir,_Le_Moulin_de_la_Galette.jpg) | パブリックドメイン |
| `face_detection_yunet_2026may.onnx` | 第10回 | 顔検出モデル（YuNet）| OpenCV Zoo |下記を参照 |


### 顔検出モデルの入手（第10回）

第10回の顔検出では、YuNet の学習済みモデルを使います。`common/` に、次のファイルを置いてください。

| ファイル | 使う OpenCV |
|---|---|
| `face_detection_yunet_2026may.onnx` | 5.x |
| `face_detection_yunet_2023mar.onnx` | 4.x |

- 授業用ファイル一式（zip）には、含まれています。
- 個別に入手する場合は、[OpenCV Zoo](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet) から、ダウンロードできます。
- OpenCV 5.x では、Haar Cascade（`CascadeClassifier`）が標準のモジュールから外れているため、第10回は YuNet を使います。

## 動作確認済みの環境

| 項目 | バージョン |
|---|---|
| OS | Windows 11 |
| Python |  3.15.2|
| OpenCV |  5.1.0|
| NumPy |  2.5.5|

OpenCV のバージョンは、`python -c "import cv2; print(cv2.__version__)"` で確認できます。他のバージョンでは、動作が異なる場合があります。

## よくある問題

| 症状 | 原因と対処 |
|---|---|
| `imread` の結果が `None` になる | ファイル名やフォルダーの誤り。`os.getcwd()` で作業フォルダーを確認し、`../common/` が正しいか確かめる。zip を展開せずに実行していないか確認する |
| 日本語を含むフォルダーで、画像が読み込めない | OpenCV は、Windows では、日本語を含むパスの読み込みに失敗することがある。作業フォルダーを、半角英数字だけのパスに移す |
| 画像が画面に収まらない | 画像が大きすぎる。`cv2.resize` で縮小してから表示する |
| 顔検出のモデルを読み込めない（第10回） | `common/` にモデルがあるか確認する。OpenCV のバージョンと、モデルの組み合わせ（5.x は `2026may`、4.x は `2023mar`）を確認する |
| `ModuleNotFoundError: No module named 'cv2'` | OpenCV がインストールされていない。[環境のインストール](<lectures/演習環境のインストール(各自のPC用).pdf>)を見直す |

## 注意事項

- 顔の写った画像や動画は、個人情報にあたる場合があります。他人の顔画像を、本人の同意なしに使ったり、公開したりしないでください。
- カメラ映像を使う演習では、映像を保存・共有しないでください。

## ライセンスと出典

| 対象 | ライセンス |
|---|---|
| サンプルプログラム（`lesson_XX/`） | GPL-3.0 |
| 授業ノート（`lectures/`） |  CC BY-NC-SA 4.0 |
| 画像・動画・モデル（`common/`） | ファイルごとに異なります。[共通ファイルの表](#共通ファイルcommon)を見てください |

- スクリプトで生成した画像は、CC0 1.0 として公開します。生成スクリプトは、生成AIの支援を受けて作成し、作成者が確認・修正しました。
- CC BY-NC-SA 4.0 の素材を再利用するときは、作成者の表示（例：「清水撮影」）と、ライセンスの表示をしてください。
- YuNet のモデルは、OpenCV Zoo のライセンスに従います（[出典](https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet)）。

## 作成者・連絡先

清水尚彦 Naohiko Shimizu <nshimizu@ip-arch.jp>

## License

- Source code (`lesson_XX/`): GNU General Public License v3.0 (see `LICENSE`)
- Lecture notes (`lectures/`): CC BY-NC-SA 4.0
- Images, videos and models (`common/`): per-file licenses; see the table above

Copyright © 2026 Naohiko Shimizu <nshimizu@ip-arch.jp>

Source: https://github.com/ip-arch/digital-imaging
