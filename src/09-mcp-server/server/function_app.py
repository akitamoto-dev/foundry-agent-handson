"""PC の購入申請の管理システム（Azure Functions の MCP サーバー）"""

import json

import azure.functions as func

app = func.FunctionApp()

# 申請の保存先：Azure Functions のストレージ アカウントの Blob
BLOB = {"path": "requests/requests.json", "connection": "AzureWebJobsStorage"}


def load(blob: func.InputStream | None) -> list[dict]:
    return json.loads(blob.read()) if blob else []


# 1. 申請の一覧。関数の名前と説明が、ツールの名前と説明になる
@app.mcp_tool()
@app.blob_input(arg_name="blob", **BLOB)  # Blob の読み取りを、Azure Functions が実行する
def list_requests(blob: func.InputStream) -> str:
    """登録済みの購入申請の一覧（番号、資産番号、金額、状態）を表示する。"""
    return json.dumps(load(blob), ensure_ascii=False)


# 2. 申請の登録。mcp_tool_property は、引数の説明である。モデルは、説明をもとに引数を判断する
@app.mcp_tool()
@app.mcp_tool_property(arg_name="asset_id", description="買い替える PC の資産番号（例：PC-004）")
@app.mcp_tool_property(arg_name="price", description="購入する PC の金額（円）")
@app.blob_input(arg_name="blob", **BLOB)
@app.blob_output(arg_name="output", **BLOB)  # Blob への書き込みを、Azure Functions が実行する
def submit_request(
    blob: func.InputStream, output: func.Out[str], asset_id: str, price: int
) -> str:
    """新しい購入申請を登録する。"""
    requests = load(blob)
    number = len(requests) + 1
    requests.append(
        {"番号": number, "資産番号": asset_id, "金額": price, "状態": "承認待ち"}
    )
    output.set(json.dumps(requests, ensure_ascii=False))
    return f"申請 {number}（{asset_id}）を登録しました。状態は「承認待ち」です。"


# 3. 申請の承認
@app.mcp_tool()
@app.mcp_tool_property(arg_name="number", description="承認する申請の番号")
@app.blob_input(arg_name="blob", **BLOB)
@app.blob_output(arg_name="output", **BLOB)
def approve_request(blob: func.InputStream, output: func.Out[str], number: int) -> str:
    """購入申請を承認し、状態を「承認済み」に変更する。"""
    requests = load(blob)
    for request in requests:
        if request["番号"] == number:
            request["状態"] = "承認済み"
            output.set(json.dumps(requests, ensure_ascii=False))
            return f"申請 {number}（{request['資産番号']}）を承認しました。"
    return f"申請 {number} はありません。"
