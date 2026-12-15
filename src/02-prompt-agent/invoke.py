"""Foundry のエージェントを、Python SDK で呼び出す

使い方：python invoke.py エージェント名 "質問"
"""

import os
import sys

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import DefaultHttpxClient

sys.stdout.reconfigure(encoding="utf-8")  # Windows のターミナルでの文字化けを防止する
load_dotenv()  # .env の値を、環境変数に読み込む
agent_name, question = sys.argv[1], sys.argv[2]

# 1. プロジェクトのエンドポイントを呼び出すクライアントを作成する
project = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(process_timeout=60),
)

# 2. エージェントの名前を指定し、そのエージェントを呼び出すクライアントを取得する
# http_client：OS のプロキシの設定を利用する。省略すると、プロキシを経由する社内ネットワークでは、接続がタイムアウトする
client = project.get_openai_client(
    agent_name=agent_name,
    http_client=DefaultHttpxClient(),
)

# 3. 質問を送信し、回答を表示する
response = client.responses.create(input=question)
print(response.output_text)
