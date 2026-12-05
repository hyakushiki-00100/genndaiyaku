# tools/

## download_images.py(底本の画像を自宅のPCに取得する)

入院前に、自宅のPC(速い回線)で1回実行する。

1. Python 3 が入っているか確かめる。
   - Windows:「コマンドプロンプト」を開き、`python --version` と入力する。`Python 3.…` と出ればよい。出なければ https://www.python.org/ から入れる(インストール画面で「Add python.exe to PATH」にチェックを入れる)。
   - Mac:「ターミナル」を開き、`python3 --version` と入力する。
2. このリポジトリのフォルダに移動する(例:`cd C:\work\genndaiyaku`)。
3. 次を実行する。
   - Windows:`python tools\download_images.py`
   - Mac:`python3 tools/download_images.py`
4. 最後に「全121コマの取得が終わりました」と出れば完了。`source/773092/`(70枚)と `source/773093/`(51枚)ができる。
5. 途中で止まった・失敗したコマがある場合は、同じコマンドをもう一度実行する(取得済みのコマは飛ばす)。

- 合計約240MB(2026-12-03 にクラウド環境で全コマを取得したときの実測は242MB)。
- `source/` は .gitignore で Git から外してあるので、取得した画像が Git に入ることはない。
- 動作確認:2026-12-05 にクラウド環境(Linux、Python 3.13)で3コマ取得と、再実行時に取得済みを飛ばす動作を確認。**Windows・Mac での動作は未検証。**
