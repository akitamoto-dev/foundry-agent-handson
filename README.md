# Microsoft Foundry エージェント ハンズオン

Microsoft Foundry の Foundry Agent Service と、Microsoft Agent Framework で実装する Hosted Agent に関するハンズオンの教材である。MCP サーバーのホストと、利用者ごとの認証・認可も扱う。

手順書：[Foundryエージェントハンズオン手順書](docs/Foundryエージェントハンズオン手順書.md)

## 内容

| 章 | 内容 |
|---|---|
| 0. 事前準備 | ツールとロールの確認、リポジトリのクローン、Python の仮想環境の作成 |
| 1. Foundry プロジェクトの作成とモデルのデプロイ | Foundry リソース、プロジェクト、モデルのデプロイの作成 |
| 2. Prompt Agent の作成 | ポータルでのエージェントの作成と、Python SDK での呼び出し |
| 3. ツールの追加 | Code Interpreter と、Microsoft Learn MCP Server の追加 |
| 4. トレースの確認 | エージェントの処理の記録の確認 |
| 5. ナレッジの追加（Foundry IQ） | 文書と MS Learn を横断して検索するナレッジ ベースの作成 |
| 6. Toolbox の作成 | 複数のエージェントで共有するツールの集約 |
| 7. Hosted Agent のデプロイ | Microsoft Agent Framework で実装したエージェントのデプロイ |
| 8. Workflow のデプロイ | 複数の処理を順に実行する Workflow の実装とデプロイ |
| 9. （オプション） MCP サーバーのホスト | Azure Functions への MCP サーバーのデプロイ |
| 10. （オプション） MCP サーバーの利用者ごとの認証・認可 | OAuth ID パススルーと、アプリ ロールによるアクセス制御 |

## 前提

- Azure サブスクリプションと、リソースの作成とロールの割り当てに必要なロール（所有者など）
- Git、Python 3.11 以降、VS Code、Azure CLI

## フォルダーの構成

| フォルダー、ファイル | 内容 |
|---|---|
| `docs` | 手順書と画像 |
| `src` | 章ごとのコードとデータ。フォルダー名の先頭は、章の番号と一致する |
| `requirements.txt` | 端末で利用するパッケージ |
| `.env.example` | エンドポイントと名前の設定の見本 |
