# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

カレントディレクトリ内の `.txt` ファイルを読み込み、各ファイルの行数・単語数をカウントして表示するPython CLIツール。

## Commands

- **Run**: `uv run main.py` (カレントディレクトリ) / `uv run main.py <dir>` (指定ディレクトリ)
- **Sync dependencies**: `uv sync`

## Architecture

Single-file script (`main.py`). エントリーポイントは `main()` 関数。`pathlib.Path` でファイル探索、`count_file()` で行数・単語数を集計。

## Conventions

- Python 3.12+, 型ヒント使用
- プロジェクト管理は uv (`pyproject.toml`)
- テキストエンコーディングは UTF-8
