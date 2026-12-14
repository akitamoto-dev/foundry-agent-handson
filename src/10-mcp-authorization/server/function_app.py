"""PC の購入申請の管理システム（Azure Functions の MCP サーバー、ツール単位の認可つき）"""

import base64
import json

import azure.functions as func
from azure.functions.mcp import MCPToolContext

app = func.FunctionApp()

# 申請の保存先：Azure Functions のストレージ アカウントの Blob
BLOB = {"path": "requests/requests.json", "connection": "AzureWebJobsStorage"}

# 承認に必要なアプリ ロール（Microsoft Entra ID のアプリ登録で定義した値）
APPROVER_ROLE = "Request.Approve"


def load(blob: func.InputStream | None) -> list[dict]:
    return json.loads(blob.read()) if blob else []


# 追加 1：利用者の情報の取得。MCP 認証は、検証したトークンの情報を、X-MS-CLIENT-PRINCIPAL ヘッダーに追加する
def get_caller(context: MCPToolContext) -> tuple[str, list[str]]:
    """App Service 認証が検証したトークンから、利用者の名前とアプリ ロールを取得する"""
    headers = context["transport"]["properties"]["headers"]
    principal = json.loads(base64.b64decode(headers["X-MS-CLIENT-PRINCIPAL"]))
    claims = [(claim["typ"], claim["val"]) for claim in principal["claims"]]
    name = next(value for type_, value in claims if type_ == "name")
    roles = [value for type_, value in claims if type_ == "roles"]
    return name, roles


# 1. 申請の一覧
@app.mcp_tool()
@app.blob_input(arg_name="blob", **BLOB)
def list_requests(blob: func.InputStream) -> str:
    """登録済みの購入申請の一覧（番号、資産番号、金額、状態）を表示する。"""
    return json.dumps(load(blob), ensure_ascii=False)


# 2. 申請の登録
@app.mcp_tool()
@app.mcp_tool_property(arg_name="asset_id", description="買い替える PC の資産番号（例：PC-004）")
@app.mcp_tool_property(arg_name="price", description="購入する PC の金額（円）")
@app.blob_input(arg_name="blob", **BLOB)
@app.blob_output(arg_name="output", **BLOB)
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
def approve_request(
    context: MCPToolContext, blob: func.InputStream, output: func.Out[str], number: int
) -> str:
    """購入申請を承認し、状態を「承認済み」に変更する。承認者のロールが必要である。"""
    # 追加 2：承認者のロールの確認。ロールがない場合は、承認を実行せずに終了する
    name, roles = get_caller(context)
    if APPROVER_ROLE not in roles:
        return f"承認を拒否しました。{name} には、承認者のロール（{APPROVER_ROLE}）がありません。"

    requests = load(blob)
    for request in requests:
        if request["番号"] == number:
            request["状態"] = "承認済み"
            request["承認者"] = name
            output.set(json.dumps(requests, ensure_ascii=False))
            return f"申請 {number}（{request['資産番号']}）を承認しました。"
    return f"申請 {number} はありません。"
