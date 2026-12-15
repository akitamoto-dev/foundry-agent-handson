"""MCP クライアント：MCP サーバーに接続し、ツールの一覧の取得と、ツールの呼び出しを順に実行する

使い方：python client.py [エンドポイント]
        エンドポイントを省略した場合は、localhost の MCP サーバーに接続する
        キーが必要な場合は、環境変数 MCP_SERVER_KEY に設定する
"""

import asyncio
import os
import sys

import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client

sys.stdout.reconfigure(encoding="utf-8")  # Windows のターミナルでの文字化けを防止する
LOCALHOST = "http://localhost:7071/runtime/webhooks/mcp"
endpoint = sys.argv[1] if len(sys.argv) > 1 else LOCALHOST

# Azure Functions の MCP サーバーは、既定で、キーをヘッダーに指定したリクエストのみを受け付ける
key = os.environ.get("MCP_SERVER_KEY", "").strip()
http = httpx2.AsyncClient(
    headers={"x-functions-key": key} if key else None,
    timeout=httpx2.Timeout(30, read=300),  # MCP の既定値：応答のストリームを、最大 300 秒待機する
    # Azure の MCP サーバーには OS のプロキシの設定を利用し、localhost には利用しない
    trust_env=endpoint != LOCALHOST,
)

statuses: list[int] = []  # 失敗した場合に表示する、HTTP のステータス コード


async def record_status(response) -> None:
    statuses.append(response.status_code)


http.event_hooks["response"].append(record_status)


async def call(client: Client, name: str, **arguments) -> None:
    result = await client.call_tool(name, arguments)
    print(f"{name}：{result.content[0].text}")


async def main() -> None:
    # 1. MCP サーバーに接続する
    async with Client(streamable_http_client(endpoint, http_client=http)) as client:
        # 2. ツールの一覧を取得する（tools/list）
        print("<ツールの一覧>")
        for tool in (await client.list_tools()).tools:
            print(f"{tool.name}：{tool.description}")

        # 3. ツールを呼び出す（tools/call）。申請の登録は、localhost でのみ実行する
        print("\n<ツールの呼び出し>")
        if endpoint == LOCALHOST:
            await call(client, "submit_request", asset_id="PC-001", price=300000)
        await call(client, "list_requests")


try:
    asyncio.run(main())
except Exception:
    status = statuses[-1] if statuses else "応答なし"
    print(f"MCP サーバーの呼び出しに失敗しました（HTTP のステータス コード：{status}）")
    sys.exit(1)
