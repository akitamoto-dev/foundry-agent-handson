"""IT ヘルプデスクのエージェント（Hosted Agent）"""

import os
import warnings
from datetime import date
from typing import Annotated

import mcp
from agent_framework import Agent, tool
from agent_framework.foundry import FoundryChatClient
from agent_framework_foundry_hosting import FoundryToolbox, ResponsesHostServer
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

# Toolbox との MCP の接続で、初期化（initialize）の手順を利用する
# 既定（auto）は新しい版の MCP（2026-07-28）を優先し、Toolbox の応答がその形式を満たさない環境では、ツールの一覧の取得に失敗する
_mcp_client_init = mcp.Client.__init__


def _mcp_client_init_legacy(self, *args, **kwargs):
    kwargs.setdefault("mode", "legacy")
    _mcp_client_init(self, *args, **kwargs)


mcp.Client.__init__ = _mcp_client_init_legacy
warnings.filterwarnings("ignore", category=mcp.MCPDeprecationWarning)  # 初期化の手順に伴う警告を表示しない

# 端末で実行する場合は、.env の値を環境変数に読み込む（Foundry では、デプロイ時に指定した環境変数を利用する）
load_dotenv()

INSTRUCTIONS = """
あなたは、社内の IT ヘルプデスクのエージェントです。
- 日本語で、簡潔に回答する。
- 社内の規則は、検索で得た情報だけを根拠に回答する。情報がない場合は、推測せずに「社内の情報がないため、回答できません」と回答する。
- 情報を検索した場合は、回答の最後に「出典：」として、文書名またはページの URL を示す。
- PC が買い替えの対象かどうかは、check_replacement で判定する。
"""


# 1. 自作の関数：PC の購入日から、買い替えの対象かどうかを判定する。モデルは、関数の説明と引数の説明をもとに、呼び出しの要否を判断する
@tool(approval_mode="never_require")  # 利用者の承認なしで実行する
def check_replacement(purchase_date: Annotated[str, "PC の購入日（例：2022-10-03）"]) -> str:
    """PC が、買い替えの対象（購入から 4 年以上が経過）かどうかを判定する。"""
    bought, today = date.fromisoformat(purchase_date), date.today()
    years = today.year - bought.year - ((today.month, today.day) < (bought.month, bought.day))
    return f"購入から {years} 年が経過：{'買い替えの対象' if years >= 4 else '買い替えの対象外'}"


def build_agent() -> Agent:
    """エージェントを作成する（リクエストごとに呼び出される）"""
    endpoint = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
    # 端末では az login のユーザー、Foundry ではエージェント ID で認証する
    credential = DefaultAzureCredential(process_timeout=60)

    # 2. チャット クライアント：プロジェクトのエンドポイントと、モデルのデプロイ名を指定する
    client = FoundryChatClient(
        project_endpoint=endpoint,
        model=os.environ["MODEL_DEPLOYMENT_NAME"],
        credential=credential,
    )

    # 3. Toolbox：バージョンを指定しないエンドポイントを指定し、既定のバージョンのツールを利用する
    toolbox = FoundryToolbox(
        credential,
        url=f"{endpoint}/toolboxes/{os.environ['TOOLBOX_NAME']}/mcp?api-version=v1",
        tool_result_content="content_first",  # ツールの実行結果の本文を、モデルに渡す
    )

    # 4. エージェント：チャット クライアント、指示プロンプト、ツール（自作の関数と Toolbox）を組み合わせる
    return Agent(
        client=client,
        name=os.environ["HOSTED_AGENT_NAME"],
        instructions=INSTRUCTIONS,
        tools=[check_replacement, toolbox],
        default_options={"store": False},  # 会話の履歴は、5. のサーバーが管理する
    )


if __name__ == "__main__":
    # 5. サーバー：エージェントを Responses API の形式で公開する（ポート 8088）
    ResponsesHostServer(build_agent).run()
