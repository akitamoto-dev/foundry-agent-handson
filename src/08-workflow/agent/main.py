"""PC の購入申請を審査する Workflow（Hosted Agent）"""

import os
import re
import warnings
from datetime import date

import mcp
from agent_framework import Agent, WorkflowBuilder, WorkflowContext, executor
from agent_framework.foundry import FoundryChatClient
from agent_framework_foundry_hosting import (
    FoundryToolbox,
    HostedResponseRequest,
    ResponsesHostServer,
    WorkflowTurn,
)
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

# 端末で実行する場合は、.env の値を環境変数に読み込む
load_dotenv()

ENDPOINT = os.environ["FOUNDRY_PROJECT_ENDPOINT"]
CREDENTIAL = DefaultAzureCredential(process_timeout=60)

# エージェントで処理する手順ごとの、指示プロンプト
POLICY_INSTRUCTIONS = """
購入する PC の内容を、社内の PC 購入ガイドラインで検索し、照合する。
区分、メモリ、ストレージ、上限額、必要な承認、申請の期限を、箇条書きで簡潔に報告する。
買い替えの条件は、購入日の検査が完了しているため、扱わない。
"""

SPEC_INSTRUCTIONS = """
Windows 11 の最小要件のページを、MS Learn（Microsoft Learn）で検索する。
申請に記載された PC の仕様が、最小要件を満たすかどうかを 1 文で、参照したページの URL を 1 件だけ報告する。
申請に記載のない項目と、社内の規則は扱わない。
"""

DECISION_INSTRUCTIONS = """
審査の記録だけを根拠に、購入申請を次の基準で判定する。
- 課長の承認に進む：すべての項目が規則と最小要件に適合し、課長の承認が必要である
- 部長の承認に進む：すべての項目が規則と最小要件に適合し、部長の承認が必要である
- 差し戻し：規則または最小要件に適合しない項目がある
申請の期限は判定に含めず、必要な手続きに記載する。次の形式で、簡潔に回答する。
判定：（上の 3 つの基準の名前）
理由：（1〜2 文）
必要な手続き：（箇条書き）
参考：（MS Learn のページの URL）
"""


async def run_agent(name: str, instructions: str, message: str, use_toolbox: bool) -> str:
    """指示プロンプトとツールを設定したエージェントを実行し、回答の文章を返す。"""
    toolbox = FoundryToolbox(
        CREDENTIAL,
        url=f"{ENDPOINT}/toolboxes/{os.environ['TOOLBOX_NAME']}/mcp?api-version=v1",
        tool_result_content="content_first",  # ツールの実行結果の本文を、モデルに渡す
    )
    client = FoundryChatClient(
        project_endpoint=ENDPOINT,
        model=os.environ["MODEL_DEPLOYMENT_NAME"],
        credential=CREDENTIAL,
    )
    async with Agent(
        client=client,
        name=name,
        instructions=instructions,
        tools=[toolbox] if use_toolbox else [],
        default_options={"store": False},
    ) as agent:
        return (await agent.run(message)).text


def build_workflow(request: HostedResponseRequest):
    """審査の手順と順序を定義する（リクエストごとに、新しい Workflow を作成する）。"""

    # 手順 1：購入日の検査（コードで判定する。モデルは利用しない）
    @executor(id="check_date")
    async def check_date(record: str, ctx: WorkflowContext[str, str]) -> None:
        match = re.search(r"購入日[：:\s]*(\d{4}-\d{2}-\d{2})", record)
        purchase_date = match.group(1) if match else "（記載なし）"
        today = date.today()
        if match and purchase_date <= f"{today.year - 4}-{today:%m-%d}":  # 4 年前の今日以前に購入
            # 対象：検査の結果を審査の記録（record）に追加し、次の手順に渡す
            await ctx.send_message(f"{record}\n\n# 購入日の検査\n買い替えの対象である（購入から 4 年以上が経過）")
        else:
            await ctx.yield_output(  # 対象外：結果を返し、終了する
                f"判定：差し戻し\n理由：購入日「{purchase_date}」が、買い替えの条件（購入から 4 年以上が経過）を満たさない。"
            )

    # 手順 2：規則との照合（PC 購入ガイドラインを検索する）
    @executor(id="check_policy")
    async def check_policy(record: str, ctx: WorkflowContext[str]) -> None:
        report = await run_agent("check_policy", POLICY_INSTRUCTIONS, record, use_toolbox=True)
        await ctx.send_message(f"{record}\n\n# 規則との照合\n{report}")

    # 手順 3：仕様の確認（MS Learn の Windows 11 の最小要件と照合する）
    @executor(id="check_spec")
    async def check_spec(record: str, ctx: WorkflowContext[str]) -> None:
        report = await run_agent("check_spec", SPEC_INSTRUCTIONS, record, use_toolbox=True)
        await ctx.send_message(f"{record}\n\n# 仕様の確認\n{report}")

    # 手順 4：判定（ツールを利用せず、審査の記録だけで判断する）
    @executor(id="decide")
    async def decide(record: str, ctx: WorkflowContext[None, str]) -> None:
        await ctx.yield_output(
            await run_agent("decide", DECISION_INSTRUCTIONS, record, use_toolbox=False)
        )

    # 手順の順序を定義する
    return (
        WorkflowBuilder(
            name=os.environ["WORKFLOW_AGENT_NAME"],
            start_executor=check_date,
            output_from=[check_date, decide],  # 結果を返す手順
        )
        .add_edge(check_date, check_policy)
        .add_edge(check_policy, check_spec)
        .add_edge(check_spec, decide)
        .build()
    )


async def parse_response(request: HostedResponseRequest) -> WorkflowTurn[str]:
    """受信した申請の文章を、最初の手順の入力に変換する。"""
    return WorkflowTurn(input=await request.get_input_text() or "")


if __name__ == "__main__":
    # サーバー：Workflow を Responses API の形式で公開する（ポート 8088）
    ResponsesHostServer(workflow=build_workflow, parse_response=parse_response).run()
