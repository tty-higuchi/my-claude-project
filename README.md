# my-claude-project

カレントディレクトリ内の `.txt` ファイルを読み込み、各ファイルの行数・単語数をカウントして表示する Python CLI ツール。

## 必要なもの

- [uv](https://docs.astral.sh/uv/) (Python 3.12 は uv が自動インストールします)

## 使い方

```bash
# カレントディレクトリの .txt ファイルを集計
uv run main.py

# 指定ディレクトリの .txt ファイルを集計
uv run main.py path/to/dir
```

## 出力例

```
ファイル名                                行数      単語数
------------------------------------------------
notes.txt                             7       26
poem.txt                              4       17
sample.txt                            3       12
story.txt                            10       94
------------------------------------------------
合計                                   24      149
```
