"""agent フォルダーのコードを、Hosted Agent としてデプロイする"""

import io
import os
import sys
import time
import zipfile
from pathlib import Path

from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    CodeConfiguration,
    HostedAgentDefinition,
    ProtocolVersionRecord,
)
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

sys.stdout.reconfigure(encoding="utf-8")  # Windows のターミナルでの文字化けを防止する
load_dotenv()

AGENT_NAME = os.environ["WORKFLOW_AGENT_NAME"]  # エージェントの名前は、.env で指定する

# 1. agent フォルダーの中身を ZIP にまとめる
code = io.BytesIO()
with zipfile.ZipFile(code, "w", zipfile.ZIP_DEFLATED) as archive:
    for file_name in ("main.py", "requirements.txt"):
        archive.write(Path(__file__).parent / "agent" / file_name, file_name)
code.seek(0)
code.name = "agent.zip"

# 2. Hosted Agent の構成を定義する
definition = HostedAgentDefinition(
    cpu="0.5",  # 1 つのセッションに割り当てる CPU（コア）
    memory="1Gi",  # 1 つのセッションに割り当てるメモリ
    code_configuration=CodeConfiguration(
        runtime="python_3_13",
        entry_point=["python", "main.py"],
        dependency_resolution="remote_build",  # パッケージの導入は Foundry で実行する
    ),
    protocol_versions=[ProtocolVersionRecord(protocol="responses", version="2.0.0")],
    environment_variables={  # FOUNDRY_PROJECT_ENDPOINT は、Foundry が自動で設定する
        "MODEL_DEPLOYMENT_NAME": os.environ["MODEL_DEPLOYMENT_NAME"],
        "TOOLBOX_NAME": os.environ["TOOLBOX_NAME"],
        "WORKFLOW_AGENT_NAME": AGENT_NAME,
    },
)

# 3. 新しいバージョンを作成し、完了を待機する
project = AIProjectClient(
    endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(process_timeout=60),
)
start = time.time()
version = project.agents.create_version_from_code(
    agent_name=AGENT_NAME, definition=definition, code=code
)
print(f"{AGENT_NAME} のバージョン {version.version} を作成しています。")

while True:
    current = project.agents.get_version(
        agent_name=AGENT_NAME, agent_version=version.version
    )
    if current["status"] in ("active", "failed"):
        break
    print(f"  {time.time() - start:.0f} 秒：{current['status']}")
    time.sleep(10)

if current["status"] == "failed":
    sys.exit(f"デプロイに失敗しました：{current.get('error')}")
print(f"デプロイが完了しました（{time.time() - start:.0f} 秒）。")
