#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
『松平記 校訂』(国立国会図書館デジタルコレクション)の全121コマの画像を取得する。

使い方(自宅のPCで、入院前に実行する):
    python download_images.py
    (Mac・Linux では python3 download_images.py)

- 保存先:このファイルと同じフォルダの1つ上にある source/ フォルダ
  (source/773092/0001.jpg 〜 0070.jpg、source/773093/0001.jpg 〜 0051.jpg、
   source/1885126/0006.jpg 〜 0010.jpg)
- すでに取得済みのファイルは飛ばすので、途中で止まっても、もう一度実行すれば続きから取得する。
- 国立国会図書館のサーバーに負担をかけないよう、1コマごとに2秒待つ。
- 失敗したコマは3回まで取り直す。最後に、取得できなかったコマの一覧を表示する。
- Python の標準機能だけで動く(追加のインストールは不要)。
- 全部で約240MB。所要時間は回線しだいで、10〜20分程度の見込み(未検証)。
"""
import os
import sys
import time
import urllib.request
import urllib.error

# 冊子の識別子: 取得するコマ番号の範囲(range は終わりの数を含まない)
BOOKS = {
    "773092": range(1, 71),  # 巻1〜3(70コマ)
    "773093": range(1, 52),  # 巻4〜6・阿部家夢物語(51コマ)
    # 同じ明治30年校訂本の別の所蔵本(下巻)。773093 の6コマ目左ページ〜8コマ目右ページ
    # (7コマ目は「欠 MISSING」の差し替え画像)の欠けを補うため、6〜10コマ目だけ取得する
    "1885126": range(6, 11),
}
URL = "https://dl.ndl.go.jp/api/iiif/{pid}/R{frame:07d}/full/full/0/default.jpg"
WAIT_SECONDS = 2
RETRIES = 3
MIN_BYTES = 100_000  # これより小さいファイルは失敗とみなす(本物の画像は1コマ1MB以上)

here = os.path.dirname(os.path.abspath(__file__))
dest_root = os.path.join(os.path.dirname(here), "source")


def fetch(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": "matsudaira-ki-shiyaku/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    if len(data) < MIN_BYTES or not data.startswith(b"\xff\xd8"):
        raise ValueError(f"画像として小さすぎる、またはJPEGでない({len(data)}バイト)")
    tmp = path + ".part"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)
    return len(data)


def main():
    failed = []
    total = sum(len(frames) for frames in BOOKS.values())
    done = 0
    for pid, frames in BOOKS.items():
        folder = os.path.join(dest_root, pid)
        os.makedirs(folder, exist_ok=True)
        for frame in frames:
            done += 1
            path = os.path.join(folder, f"{frame:04d}.jpg")
            if os.path.exists(path) and os.path.getsize(path) >= MIN_BYTES:
                print(f"[{done}/{total}] {pid} {frame:04d} 取得済み")
                continue
            url = URL.format(pid=pid, frame=frame)
            for attempt in range(1, RETRIES + 1):
                try:
                    size = fetch(url, path)
                    print(f"[{done}/{total}] {pid} {frame:04d} 取得 {size // 1024}KB")
                    break
                except (urllib.error.URLError, ValueError, OSError) as e:
                    print(f"[{done}/{total}] {pid} {frame:04d} 失敗({attempt}回目): {e}")
                    time.sleep(WAIT_SECONDS * 5)
            else:
                failed.append(f"{pid}/{frame:04d}")
            time.sleep(WAIT_SECONDS)
    print()
    if failed:
        print("取得できなかったコマ:", " ".join(failed))
        print("しばらく待ってから、もう一度実行してください(取得済みのコマは飛ばします)。")
        sys.exit(1)
    print(f"全{total}コマの取得が終わりました。保存先: {dest_root}")


if __name__ == "__main__":
    main()
