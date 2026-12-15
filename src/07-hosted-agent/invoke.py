"""エージェントを呼び出す

使い方：python invoke.py エージェント名 "質問"
        localhost のエージェントを呼び出す場合は、エージェント名に local を指定する
"""

import os
import sys

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv
from openai import DefaultHttpxClient, OpenAI

sys.stdout.reconfigure(encoding="utf-8")  # Windows のターミナルでの文字化けを防止する
load_dotenv()
agent_name, question = sys.argv[1], sys.argv[2]

if agent_name == "local":
    # localhost のサーバーを呼び出す（認証は不要）。OS のプロキシの設定は、localhost の除外を含まない場合があるため、利用しない
    client = OpenAI(
        base_url="http://localhost:8088",
        api_key="local",
        http_client=DefaultHttpxClient(trust_env=False),
    )
else:
    # Foundry のエージェントのエンドポイントを呼び出す
    project = AIProjectClient(
        endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
        credential=DefaultAzureCredential(process_timeout=60),
    )
    # OS のプロキシの設定を利用する。省略すると、プロキシを経由する社内ネットワークでは、接続がタイムアウトする
    client = project.get_openai_client(agent_name=agent_name, http_client=DefaultHttpxClient())

response = client.responses.create(input=question)

# 利用したツールと、回答を表示する
for item in response.output:
    if item.type in ("mcp_call", "function_call"):
        print(f"[ツール] {item.name} {item.arguments}")
    elif item.type == "oauth_consent_request":
        print(f"[同意] 次の URL を開き、サインインと同意の後に、再度実行してください。\n{item.consent_link}")
print(response.output_text)
