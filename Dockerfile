FROM python:3.10-slim

# Graphvizインストール
RUN apt-get update && apt-get install -y graphviz && rm -rf /var/lib/apt/lists/*

# 作業ディレクトリ
WORKDIR /app

# アプリコピー
COPY . .

# Python依存関係
RUN pip install -r requirements.txt

# ポート設定
EXPOSE 10000

# 起動コマンド
CMD ["python", "app.py"]
