# 概要

## アーキテクチャ

架空の会社の IT ヘルプデスクで、PC の買い替えに関する質問への回答と、購入申請の審査を担当する AI エージェントを、Microsoft Foundry に構築する。Foundry ポータルで作成する Prompt Agent と、Microsoft Agent Framework のコードをデプロイする Hosted Agent が、1 つの Toolbox を共有する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

## 目次

- [基礎知識](#基礎知識)
- [0. 事前準備](#0-事前準備)
- [1. Foundry プロジェクトの作成とモデルのデプロイ](#1-foundry-プロジェクトの作成とモデルのデプロイ)
- [2. Prompt Agent の作成](#2-prompt-agent-の作成)
- [3. ツールの追加](#3-ツールの追加)
- [4. トレースの確認](#4-トレースの確認)
- [5. ナレッジの追加（Foundry IQ）](#5-ナレッジの追加foundry-iq)
- [6. Toolbox の作成](#6-toolbox-の作成)
- [7. Hosted Agent のデプロイ](#7-hosted-agent-のデプロイ)
- [8. Workflow のデプロイ](#8-workflow-のデプロイ)
- [9. （オプション） MCP サーバーのホスト](#9-オプション-mcp-サーバーのホスト)
- [10. （オプション） MCP サーバーの利用者ごとの認証・認可](#10-オプション-mcp-サーバーの利用者ごとの認証認可)

## リポジトリの構成

手順書とコードを、1 つのリポジトリで管理する。コードとデータは `src` の中に章ごとのフォルダーで配置し、フォルダー名の先頭を章の番号と一致させる。コードとデータを使用しない章には、フォルダーを作成しない。

```text
foundry-agent-handson/
├── README.md                        概要、手順書へのリンク
├── requirements.txt                 端末で利用するパッケージ（全章で共通、バージョンを固定）
├── .env.example                     エンドポイントと名前の設定の見本（.env に複製して利用）
├── .gitignore                       .env、.venv などを Git の管理から除外
├── docs/
│   ├── Foundryエージェントハンズオン手順書.md
│   └── images/                      手順書の画像
└── src/
    ├── 02-prompt-agent/
    │   └── invoke.py                Python SDK による、エージェントの呼び出し
    ├── 03-tools/
    │   └── pc-inventory.csv         Code Interpreter で集計する PC の台帳
    ├── 05-foundry-iq/
    │   └── pc-guideline.pdf         Foundry IQ で検索する PC 購入ガイドライン
    ├── 07-hosted-agent/
    │   ├── agent/                   Hosted Agent としてデプロイするコード
    │   │   ├── main.py
    │   │   └── requirements.txt     Hosted Agent で利用するパッケージ
    │   ├── deploy.py                デプロイ
    │   └── invoke.py                エージェントの呼び出し（localhost の Hosted Agent にも対応）
    ├── 08-workflow/
    │   ├── agent/                   Workflow のコード（構成は 7 章と同じ）
    │   ├── deploy.py
    │   └── invoke.py
    ├── 09-mcp-server/               購入申請の MCP サーバーのコード（Azure Functions）
    └── 10-mcp-authorization/        9 章のコードに、利用者ごとの認可を追加した内容
```

- **`agent` フォルダーの分離**：Hosted Agent のデプロイでは、`agent` フォルダーの中身だけを ZIP にまとめて送信する。端末で実行するスクリプトは、`agent` の外に配置する
- **章ごとの独立**：デプロイと呼び出しのスクリプトは、章ごとに配置する。各章のコードを、その章のフォルダーの中だけで確認可能にするためである
- **設定の分離**：プロジェクトのエンドポイントなどの値は、コードに記載せず、`.env` に記載する

# 基礎知識

## Azure のリソースの階層

**Azure のリソースは、管理グループ、サブスクリプション、リソース グループ、リソースの 4 つの階層で管理する。サブスクリプションは、1 つの Microsoft Entra テナントに関連付けられる**。上位の階層に適用した設定は、下位の階層に継承される。

<img src="https://learn.microsoft.com/ja-jp/azure/cloud-adoption-framework/ready/landing-zone/design-area/media/azure-scopes-billing.svg" alt="Azure のリソースの階層" style="width:330px"><br>*MS Learn の「Azure 課金プランと Microsoft Entra テナント」の図。1 つの Microsoft Entra テナントの配下に、管理グループ、サブスクリプション、リソース グループ、リソースが並ぶ構成。EA、CSP、PAYG は、サブスクリプションの契約の種類*

| 階層 | 説明 |
|---|---|
| テナント | ユーザーやグループを管理する、認証の基盤である（Microsoft Entra ID） |
| 管理グループ | 複数のサブスクリプションのアクセス、ポリシー、コンプライアンスを、まとめて管理するコンテナーである |
| サブスクリプション | リソースと料金を管理する範囲である。作成可能なリソースの量に、制限（クォータ）がある |
| リソース グループ | 関連するリソースをまとめて、デプロイと管理を実施するコンテナーである |
| リソース | 仮想マシン、ストレージ、データベースなど、作成するサービスのインスタンスである |

## Microsoft Entra ロールと Azure ロール

**ロールは、ユーザーやグループを管理する Microsoft Entra ロールと、Azure のリソースを管理する Azure ロールに分かれる。Azure ロールは、さらに、コントロール プレーンのロールと、データ プレーンのロールに分かれる**（[MS Learn：Azure ロール、Microsoft Entra ロール、従来のサブスクリプション管理者ロール › Azure ロールと Microsoft Entra ロールの違い](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/rbac-and-directory-admin-roles#differences-between-azure-roles-and-microsoft-entra-roles)）。利用者のリクエストは、操作の種類ごとに異なる API に送信される。API は、利用者に割り当てられたロールを確認し、操作を許可する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 34, "rankSpacing": 56, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  U["<div style='text-align:left;white-space:nowrap;min-width:10px;line-height:1.55;padding:4px 8px'><b>利用者</b><br>ユーザー、アプリケーション</div>"]
  GR["<div style='text-align:left;white-space:nowrap;min-width:220px;line-height:1.55;padding:4px 8px'><b>Microsoft Graph</b><br><span style='font-size:13px;color:rgb(73,80,87)'>graph.microsoft.com</span></div>"]
  ARM["<div style='text-align:left;white-space:nowrap;min-width:220px;line-height:1.55;padding:4px 8px'><b>Azure Resource Manager</b><br><span style='font-size:13px;color:rgb(73,80,87)'>management.azure.com</span></div>"]
  RP["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>リソース プロバイダー</b><br><span style='font-size:13px;color:rgb(73,80,87)'>Microsoft.Storage など</span></div>"]
  EP["<div style='text-align:left;white-space:nowrap;min-width:220px;line-height:1.55;padding:4px 8px'><b>リソースのエンドポイント</b><br><span style='font-size:13px;color:rgb(73,80,87)'>例：アカウント名.blob.core.windows.net</span></div>"]
  subgraph WAZR[" "]
  subgraph AZR["<div style='width:405px;display:flex;justify-content:space-between;white-space:nowrap;padding:0 12px;font-size:15px;line-height:18px;position:relative;top:2px'><b style='color:rgb(24,100,171)'>Azure のリソース</b><b style='color:rgb(24,100,171)'>モノ（リソース）の管理</b></div>"]
    CO["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>リソースの管理</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:290px;'>リソースの作成、変更、削除</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:290px;'>Azure ロールの割り当て</div></div>"]
    DO["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>データと機能の利用</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:290px;'>データの読み取りと書き込み</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:290px;'>機能の呼び出し</div></div>"]
  end
  end
  subgraph WEID[" "]
  subgraph EID["<div style='width:405px;display:flex;justify-content:space-between;white-space:nowrap;padding:0 12px;font-size:15px;line-height:18px;position:relative;top:2px'><b style='color:rgb(201,42,42)'>Microsoft Entra ID</b><b style='color:rgb(201,42,42)'>人（ID）の管理</b></div>"]
    EO["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>ユーザー、グループ、アプリケーションの管理</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:290px;'>ユーザーとグループの作成</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:290px;'>アプリケーションの登録</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:290px;'>Microsoft Entra ロールの割り当て</div></div>"]
  end
  end
  U -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b style='color:rgb(201,42,42)'>Microsoft Entra ロール</b><br>例：グローバル管理者、ユーザー管理者</div>" --> GR
  GR ---> EO
  U -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b style='color:rgb(24,100,171)'>Azure ロール（コントロール プレーン）</b><br>例：所有者、共同作成者</div>" --> ARM
  ARM --> RP
  RP --> CO
  U -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b style='color:rgb(28,126,214)'>Azure ロール（データ プレーン）</b><br>例：Storage Blob Data Contributor</div>" --> EP
  EP ---> DO
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  class U,GR,ARM,RP,EP box
  style EO fill:#fff5f5,stroke:#c92a2a
  style CO fill:#d0ebff,stroke:#1864ab
  style DO fill:#edf6ff,stroke:#4dabf7
  style EID fill:#fffafa,stroke:#c92a2a
  style AZR fill:#f8fbff,stroke:#0078d4
  linkStyle 0,1 stroke:#c92a2a,stroke-width:1.5px
  linkStyle 2,3,4 stroke:#1864ab,stroke-width:1.5px
  linkStyle 5,6 stroke:#4dabf7,stroke-width:1.5px
  style WAZR fill:none,stroke:none
  style WEID fill:none,stroke:none
```

ロールを分けている目的は、担当に必要な権限のみを割り当てること（最小特権の原則）である。

- **ID の管理者**（Microsoft Entra ロールのみ）：ユーザーの作成は可能で、Azure のリソースの操作は不可である
- **リソースの管理者**（コントロール プレーンのロールのみ）：リソースの作成は可能である。データの操作には、データ プレーンのロールが必要である
- **開発者**（データ プレーンのロールのみ）：データやモデルの利用は可能で、リソースの作成と削除は不可である

**<Microsoft Entra ロール>**

Microsoft Entra ロールは、Microsoft Entra ID のユーザー、グループ、アプリケーションなどの管理を許可する。Azure のリソースの操作は含まない。

| ロール | 許可される操作 |
|---|---|
| グローバル管理者 | Microsoft Entra ID のすべての管理 |
| ユーザー管理者 | ユーザーとグループの管理 |
| アプリケーション管理者 | アプリケーションの登録と管理 |

**<コントロール プレーン>**

コントロール プレーンは、リソースの作成や設定の変更などの、管理の操作である。リクエストは、すべて Azure Resource Manager（`management.azure.com`）が受け付ける。Azure Resource Manager は、認証とロールの確認の後、リクエストを、サービスごとのリソース プロバイダー（Microsoft.Storage など）に転送する（[MS Learn：Azure コントロール プレーンとデータ プレーン › コントロール プレーン](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/control-plane-and-data-plane#control-plane)）。リソース プロバイダーは、サブスクリプションに登録して利用する。次のロールは、すべての種類のリソースに共通である。

| ロール | リソースの作成と管理 | ロールの割り当て |
|---|:---:|:---:|
| 所有者 | ◯ | ◯ |
| 共同作成者 | ◯ | × |
| 閲覧者 | 表示のみ | × |
| ユーザー アクセス管理者 | 表示のみ | ◯ |

**<データ プレーン>**

データ プレーンは、リソースが保持するデータや機能を利用する操作である。リクエストは、リソースごとのエンドポイントに送信される。所有者や共同作成者のロールは、データ プレーンの操作を含まないため、サービスごとのロールを別に割り当てる。

| ロール | サービス | 許可される操作 |
|---|---|---|
| Foundry User | Microsoft Foundry | エージェントの作成と実行 |
| Search Index Data Reader<br>（検索インデックス データ閲覧者） | Azure AI Search | インデックスの検索 |
| Storage Blob Data Contributor | Azure Storage | Blob の読み取りと書き込み |

**<セキュリティ プリンシパル>**

ロールの割り当て先になる ID を、セキュリティ プリンシパルという。セキュリティ プリンシパルは、人を表すユーザー プリンシパルと、アプリケーションやサービスを表すサービス プリンシパルに分かれる。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"nodeSpacing": 24, "rankSpacing": 40, "padding": 10, "wrappingWidth": 400, "minNodeWidth": 0}}}%%
flowchart TB
  P["<div style='text-align:left'><b>セキュリティ プリンシパル</b><br>Microsoft Entra ID で認証と認可を受ける ID</div>"]
  U["<div style='text-align:left'><b>ユーザー プリンシパル</b><br>・人が使用<br>・<b>資格情報：パスワード、多要素認証など</b></div>"]
  S["<div style='text-align:left'><b>サービス プリンシパル</b><br>・アプリケーションやサービスが使用</div>"]
  S1["<div style='text-align:left'><b>アプリケーション</b><br>・<b>アプリ登録</b>で作成<br>・<b>資格情報：利用者が管理</b></div>"]
  S2["<div style='text-align:left'><b>マネージド ID</b><br>・Azure のリソースで有効化<br>・<b>資格情報：Azure が管理</b></div>"]
  S3["<div style='text-align:left'><b>エージェント ID</b><br>・エージェント ID ブループリントから作成<br>・<b>資格情報：ブループリントが保持</b></div>"]
  P ---- U
  P --- S
  S --- S1
  S --- S2
  S --- S3
  classDef box fill:#ffffff,stroke:#495057
  class P,U,S,S1,S2,S3 box
  linkStyle 0,1,2,3,4 stroke:#868e96
```

- **マネージド ID**：Azure のリソースが、別のリソースを利用する際の ID である。資格情報を Azure が管理するため、利用者による保管と更新は不要である
- **エージェント ID**：AI エージェントのための ID で、サービス プリンシパルの一種である
- **グループ**：複数のユーザーなどをまとめたグループも、ロールの割り当て先に指定可能である

**<ロールの割り当てとスコープ>**

ロールの割り当てでは、セキュリティ プリンシパル（誰に）、ロール（何を）、スコープ（どの範囲に対して）の 3 つを指定する（[MS Learn：Azure ロールベースのアクセス制御 (Azure RBAC) とは › ロールの割り当て](https://learn.microsoft.com/ja-jp/azure/role-based-access-control/overview#role-assignments)）。

<img src="https://learn.microsoft.com/ja-jp/azure/role-based-access-control/media/overview/rbac-overview.png" alt="ロールの割り当て" style="width:440px"><br>*MS Learn の「ロールの割り当て」の図。Marketing グループ（セキュリティ プリンシパル）に、共同作成者（ロール）を、pharma-sales リソース グループ（スコープ）で割り当てる例。Marketing グループのユーザーは、このリソース グループの中のリソースを作成、管理可能になる*

- **スコープ**：リソースの階層（管理グループ、サブスクリプション、リソース グループ、リソース）から指定する。上位のスコープへの割り当ては、下位のスコープに継承される
- **割り当てに必要な権限**：ロールを割り当てるユーザーには、所有者、ユーザー アクセス管理者などの、ロールの割り当ての権限を含むロールが必要である

# 0. 事前準備

操作に必要なツール、リソース プロバイダー、ロールの割り当てを確認し、リソース グループの作成、リポジトリのクローン、Python の仮想環境の作成を実施する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:4px solid rgb(224,49,49);padding:4px 9px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:4px solid rgb(224,49,49);padding:4px 9px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#e03131,stroke-width:4px
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

- [0.1 前提](#01-前提)
  - [ツール](#ツール)
  - [リソース プロバイダー](#リソース-プロバイダー)
  - [ロールの割り当て](#ロールの割り当て)
- [0.2 ハンズオン](#02-ハンズオン)
  - [リソース グループを作成する](#リソース-グループを作成する)
  - [リポジトリをクローンする](#リポジトリをクローンする)
  - [Python の仮想環境を作成する](#python-の仮想環境を作成する)

## 0.1 前提

### ツール

次のツールが端末にインストール済みで、ターミナルから実行可能であることを前提とする。

| ツール | バージョン | 用途 |
|---|---|---|
| Git | 安定版 | リポジトリのクローン |
| Python | 3.11 以降 | エージェントの実装、デプロイ、呼び出し |
| VS Code | 安定版 | コードの編集、ターミナル |
| Azure CLI | 2.80 以降 | Azure へのサインイン |

VS Code のターミナルで、次のコマンドを実行し、バージョンが表示されることを確認する。Windows の場合は、PowerShell を利用する。

```bash
git --version
python --version
az version
```

Git Bash を利用し、`az version` で `az: command not found` と表示された場合は、次のコマンドを実行した後、再度確認する。Git Bash の設定ファイル（`~/.bashrc`）に設定を追記するため、実行は 1 回のみでよい。

```bash
echo "alias az='az.cmd'" >> ~/.bashrc
source ~/.bashrc
```

次にターミナルを開いた際に、`~/.bash_profile` の作成を知らせる WARNING が 1 回表示される場合があるが、対応は不要である。

### リソース プロバイダー

次のリソース プロバイダーが、サブスクリプションに登録済みであることを前提とする。Azure ポータルでリソースを作成する場合、未登録のリソース プロバイダーは、通常、自動で登録される。登録は、サブスクリプションに対する操作であり、サブスクリプションのスコープの所有者または共同作成者が必要である（[MS Learn：Azure リソース プロバイダーと種類 › リソース プロバイダーの登録](https://learn.microsoft.com/ja-jp/azure/azure-resource-manager/management/resource-providers-and-types#register-resource-provider)）。

| リソース プロバイダー | 作成するリソース |
|---|---|
| `Microsoft.CognitiveServices` | Foundry リソース、プロジェクト、モデルのデプロイ |
| `Microsoft.Insights` | Application Insights |
| `Microsoft.OperationalInsights` | Log Analytics ワークスペース |
| `Microsoft.Search` | Foundry IQ（Azure AI Search） |

- **登録の確認**：Azure ポータルで、サブスクリプションの［リソース プロバイダー］を開き、［状態］が［Registered］であることを確認する
- **リソース グループのスコープのロールのみを保有する場合**：登録の権限がないため、サブスクリプションの管理者が、事前に登録する

### ロールの割り当て

**操作するユーザーには、コントロール プレーンのロールが割り当て済みであることを前提とする。このロールは、リソースの作成と、ロールの割り当てに利用する**。以降の章で割り当てる Azure ロールは、データ プレーンのロールのみである。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 40, "rankSpacing": 150, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph RG["<div style='width:532px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>サブスクリプション、またはリソース グループ</b></div>"]
    R1["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>次のいずれかのロール</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:330px;'><b>所有者</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:330px;'><b>共同作成者</b> と <b>ユーザー アクセス管理者</b></div></div>"]
  end
  U["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>開発者</b><br>ユーザー プリンシパル</div>"]
  U <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><span style='display:inline-block;min-width:22px;height:22px;line-height:22px;border-radius:11px;background:rgb(52,58,64);color:white;text-align:center;font-weight:bold;margin-right:8px'>1</span>割り当て</div>" --> R1
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class R1 box
  style RG fill:#f8f9fa,stroke:#868e96
  class U pr
  linkStyle 0 stroke:#343a40,marker-end:none
```

| # | スコープ<br><span style='white-space:nowrap'>（アクセス制御 (IAM) を設定するリソース）</span> | ロール | セキュリティ プリンシパル<br>（割り当て先） | 用途 |
|---|---|---|---|---|
| 1 | サブスクリプション、またはリソース グループ | 次のいずれか<br>・所有者<br>・共同作成者と、ユーザー アクセス管理者 | 開発者<br>（ユーザー プリンシパル） | ・リソースの作成と管理<br>・ロールの割り当て |

- **スコープ**：リソース グループを作成する場合は、サブスクリプションのスコープのロールが必要である。作成済みのリソース グループを利用する場合は、リソース グループのスコープで足りる
- **ロールの割り当てを実施しないユーザー**：複数人で利用する場合、共有するリソースを作成しないユーザーは、共同作成者のみで足りる

割り当て済みのロールは、次の手順で確認する。

1. Azure ポータルで、サブスクリプションまたはリソース グループを開き、［アクセス制御 (IAM)］を選択する
2. ［アクセスの確認］のタブの割り当ての一覧に、所有者（Owner）などのロールが表示されることを確認する

![00-02](images/ch0-02-iam-check-marked.png)
*［アクセス制御 (IAM)］の［アクセスの確認］の画面。サインインしたユーザーに割り当て済みのロールの一覧を、Owner で絞り込んだ状態*

## 0.2 ハンズオン

- リソース グループを作成する
- リポジトリをクローンする
- Python の仮想環境を作成する

### リソース グループを作成する

作成する Azure のリソースを、1 つのリソース グループにまとめる。作成済みのリソース グループを利用する場合は、この手順を省略する。

1. ブラウザーで [Azure ポータル](https://portal.azure.com) を開き、利用するサブスクリプションがあるテナントにサインインする
2. 上部の検索ボックスに「リソース グループ」と入力し、［リソース グループ］を選択する
3. ［作成］を選択し、次の値を入力する

| 項目 | 値 |
|---|---|
| サブスクリプション | 利用するサブスクリプション |
| リソース グループ名 | `rg-fdyagenthandson` |
| リージョン | Japan East |

![00-01](images/ch0-01-create-resource-group-marked.png)
*［リソース グループを作成します］の画面。名前とリージョンを入力した状態*

4. ［レビューと作成］を選択し、検証に成功した後、［作成］を選択する

確認：リソース グループの一覧に、`rg-fdyagenthandson` が表示される。

### リポジトリをクローンする

1. ターミナルで、リポジトリを配置するフォルダーに移動し、リポジトリをクローンする

```bash
git clone https://github.com/akitamoto-dev/foundry-agent-handson.git
cd foundry-agent-handson
```

2. リポジトリのフォルダーを VS Code で開く

```bash
code .
```

確認：VS Code のエクスプローラーに、リポジトリのファイルが表示される。

### Python の仮想環境を作成する

1. VS Code のターミナルで、リポジトリのフォルダーに仮想環境 `.venv` を作成する

```bash
python -m venv .venv
```

2. 仮想環境を有効にする

Windows（PowerShell）の場合：

```powershell
# 開いているターミナルでのみ、スクリプトの実行を許可する
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned -Force
# 仮想環境を有効にする
.venv\Scripts\Activate.ps1
```

Windows の既定の設定では、PowerShell のスクリプトの実行が無効であり、許可のコマンドを省略すると、`Activate.ps1` はエラーになる。許可は、ターミナルを閉じると解除される（[MS Learn：Set-ExecutionPolicy › 例 6: 現在の PowerShell セッションの実行ポリシーを設定する](https://learn.microsoft.com/ja-jp/powershell/module/microsoft.powershell.security/set-executionpolicy?view=powershell-5.1#6-powershell)）。組織のポリシーで、スクリプトの実行が禁止されている場合は、Git Bash を利用する。

macOS、Linux、Windows（Git Bash）の場合：

```bash
# macOS、Linux の場合
source .venv/bin/activate

# Windows（Git Bash）の場合
source .venv/Scripts/activate
```

3. 教材のパッケージを導入する。2 分程度で完了する

```bash
python -m pip install -r requirements.txt
```

確認：プロンプトの先頭に `(.venv)` が表示され、次のコマンドがエラーなしで終了する。

```bash
python -c "import agent_framework, azure.ai.projects; print('OK')"
```

ターミナルを新しく開いた場合は、仮想環境を有効にするコマンドを、再度実行する。PowerShell の場合は、スクリプトの実行を許可するコマンドも、あわせて実行する。

# 1. Foundry プロジェクトの作成とモデルのデプロイ

エージェントの作成に必要な、Foundry リソース、プロジェクト、モデルのデプロイを作成する。章の最後に、モデルの応答を確認する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style MD stroke:#e03131,stroke-width:4px
  style AI stroke:#e03131,stroke-width:4px
  style LA stroke:#e03131,stroke-width:4px
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#e03131,stroke-width:4px
  style PJ fill:#ffffff,stroke:#e03131,stroke-width:4px
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

- [1.1 基礎知識](#11-基礎知識)
  - [Foundry リソースとプロジェクト](#foundry-リソースとプロジェクト)
  - [Foundry のロール](#foundry-のロール)
  - [モデルのデプロイの種類](#モデルのデプロイの種類)
- [1.2 設計](#12-設計)
  - [リソースの構成](#リソースの構成)
  - [ロールの割り当て](#ロールの割り当て-1)
- [1.3 ハンズオン](#13-ハンズオン)
  - [Foundry リソースとプロジェクトを作成する](#foundry-リソースとプロジェクトを作成する)
  - [モデルをデプロイする](#モデルをデプロイする)
  - [Foundry User を割り当てる](#foundry-user-を割り当てる)
  - [(テスト) モデルの応答を確認する](#テスト-モデルの応答を確認する)

## 1.1 基礎知識

### Foundry リソースとプロジェクト

**Foundry リソースは、モデルのデプロイと設定を保持する、Azure のリソースである。プロジェクトは、Foundry リソースの中に作成し、エージェントを保持する**。1 つの Foundry リソースに、複数のプロジェクトを作成可能である。モデルのデプロイは、すべてのプロジェクトから利用する（[MS Learn：Microsoft Foundry アーキテクチャ › Foundry リソース階層](https://learn.microsoft.com/ja-jp/azure/foundry/concepts/architecture#foundry-resource-hierarchy)）。

<img src="https://learn.microsoft.com/ja-jp/azure/foundry/media/architecture/architecture.svg" alt="Foundry リソース階層" style="width:560px"><br>*MS Learn の「Foundry リソース階層」の図。Foundry リソースが、モデルのデプロイ（Model deployments）、セキュリティの設定（Security settings）、接続(Connection)、2 つのプロジェクトを保持し、接続(Connection) で参照するリソース（Connected resources）を利用する構成*

同じ階層を、エージェントの開発で利用する要素で示す。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 26, "rankSpacing": 80, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph FR["<div style='width:638px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b style='color:rgb(0,120,212)'>Foundry リソース</b></div>"]
    PA["<div style='text-align:left;white-space:nowrap;padding:2px 6px 6px 6px;line-height:1.5'><b style='color:rgb(0,120,212)'>プロジェクト A</b><div style='background:rgb(234,243,252);padding:5px 14px;margin-top:6px;min-width:180px'>エージェント</div><div style='background:rgb(234,243,252);padding:5px 14px;margin-top:6px;min-width:180px'>Toolbox</div><div style='background:rgb(234,243,252);padding:5px 14px;margin-top:6px;min-width:180px'>ファイル、評価</div></div>"]
    PB["<div style='text-align:left;white-space:nowrap;padding:2px 6px 6px 6px;line-height:1.5'><b style='color:rgb(0,120,212)'>プロジェクト B</b><div style='background:rgb(234,243,252);padding:5px 14px;margin-top:6px;min-width:180px'>エージェント</div><div style='background:rgb(234,243,252);padding:5px 14px;margin-top:6px;min-width:180px'>Toolbox</div><div style='background:rgb(234,243,252);padding:5px 14px;margin-top:6px;min-width:180px'>ファイル、評価</div></div>"]
    MD["<div style='text-align:left;white-space:nowrap;min-width:180px;line-height:1.55;padding:4px 8px'><b>モデルのデプロイ</b></div>"]
    CN["<div style='text-align:left;white-space:nowrap;min-width:180px;line-height:1.55;padding:4px 8px'><b>接続(Connection)</b></div>"]
    SE["<div style='text-align:left;white-space:nowrap;min-width:180px;line-height:1.55;padding:4px 8px'><b>セキュリティの設定</b></div>"]
  end
  X["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px;line-height:1.5'><b style='color:rgb(46,125,50)'>接続(Connection) で参照するリソース</b><div style='background:rgb(255,255,255);border:1px solid rgb(46,125,50);padding:6px 14px;margin-top:8px;min-width:230px;text-align:left'>Foundry IQ（Azure AI Search）</div><div style='background:rgb(255,255,255);border:1px solid rgb(46,125,50);padding:6px 14px;margin-top:8px;min-width:230px;text-align:left'>Application Insights</div><div style='background:rgb(255,255,255);border:1px solid rgb(46,125,50);padding:6px 14px;margin-top:8px;min-width:230px;text-align:left'>Azure Storage、Azure Key Vault</div></div>"]
  PA ~~~ MD
  PA ~~~ CN
  PB ~~~ CN
  PB ~~~ SE
  CN --> X
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  class PA,PB,MD,CN,SE fr
  class X conn
  style FR fill:#eef1f8,stroke:#0078d4
  linkStyle 4 stroke:#343a40
```

- **Foundry リソース**：モデルのデプロイ、セキュリティの設定、接続(Connection) を保持する。すべてのプロジェクトで共有する
- **プロジェクト**：エージェント、Toolbox、ファイル、評価を保持する。チームやユース ケースごとに作成し、ほかのプロジェクトから分離する
- **接続(Connection)**：外部のリソースの呼び出し先のエンドポイント、認証の種類、必要な資格情報（API キーなど）を保持する設定である。Foundry リソースに作成した接続(Connection) は、すべてのプロジェクトで利用可能である。プロジェクトに作成した接続(Connection) は、そのプロジェクトのみで利用可能である
- **接続(Connection) で参照するリソース**：検索やトレースの保存を担当する、別の Azure のリソースである。ネットワークとアクセス制御は、Foundry リソースとは別に管理する

Foundry リソースを共有するプロジェクトは、障害、クォータの消費、設定の誤りの影響も共有する。本番のワークロードで影響の範囲を分ける場合は、ワークロードごとに Foundry リソースを作成する。

### Foundry のロール

**Foundry の操作も、コントロール プレーンとデータ プレーンに分かれ、必要なロールが異なる。Foundry リソースを管理する管理者には、コントロール プレーンのロールを、エージェントを開発する開発者には、データ プレーンのロールを割り当てる**。モデルのデプロイとプロジェクトの作成は、コントロール プレーンの操作である。エージェントの作成と実行は、データ プレーンの操作である。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 36, "rankSpacing": 64, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  UA["<div style='text-align:left;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>管理者</b><br>IT 部門など</div>"]
  UD["<div style='text-align:left;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>開発者</b><br>エージェントを開発</div>"]
  ARM["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>Azure Resource Manager</b><br><span style='font-size:13px;color:rgb(73,80,87)'>management.azure.com</span></div>"]
  EP["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>Foundry のエンドポイント</b><br><span style='font-size:13px;color:rgb(73,80,87)'>リソース名.services.ai.azure.com</span></div>"]
  subgraph FR["<div style='width:386px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
    MG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>リソースの管理</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'>Foundry リソースの作成と設定</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'>モデルのデプロイ</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'>プロジェクトの作成</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'>ロールの割り当て</div></div>"]
    DV["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>プロジェクトの中の操作</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'>エージェントの作成と実行</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'>Toolbox の作成</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'>ファイルのアップロード、評価の実行</div></div>"]
  end
  UA -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b style='color:rgb(24,100,171)'>コントロール プレーン</b><br>ロール：所有者、Foundry Account Owner など</div>" --> ARM
  ARM --> MG
  UD -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b style='color:rgb(28,126,214)'>データ プレーン</b><br>ロール：Foundry User など</div>" --> EP
  EP --> DV
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  class UA,UD,ARM,EP box
  style MG fill:#d0ebff,stroke:#1864ab
  style DV fill:#edf6ff,stroke:#4dabf7
  style FR fill:#eef1f8,stroke:#0078d4
  linkStyle 0,1 stroke:#1864ab,stroke-width:1.5px
  linkStyle 2,3 stroke:#4dabf7,stroke-width:1.5px
```

「所有者」と「共同作成者」は、コントロール プレーンのロールであり、エージェントの作成と実行の権限を含まない。サブスクリプションの所有者がエージェントを開発する場合も、データ プレーンのロール（Foundry User など）が必要である。

**<ロールの種類>**

ロールは、担当に応じて選択する。Foundry Owner は、コントロール プレーンとデータ プレーンの両方の操作を含む（[MS Learn：Microsoft Foundry のロールベースのアクセス制御 › 各組み込みロールの権限](https://learn.microsoft.com/ja-jp/azure/foundry/concepts/rbac-foundry#permissions-for-each-built-in-role)）。所有者と共同作成者は、すべての Azure のリソースに共通のロールであり、ほかは、Foundry のロールである。

| 担当 | ロール | リソースの管理<br>（コントロール プレーン） | プロジェクトの中の操作<br>（データ プレーン） | ロールの割り当て |
|---|---|:---:|:---:|:---:|
| 管理 | 所有者 | ◯ | × | ◯ |
| 管理 | 共同作成者 | ◯ | × | × |
| 管理 | Foundry Account Owner | ◯ | × | ◯<br>（Foundry&nbsp;User&nbsp;など） |
| 開発 | Foundry Project Manager | プロジェクトの作成のみ | ◯ | ◯<br>（Foundry&nbsp;User&nbsp;のみ） |
| 開発 | Foundry User | × | ◯ | × |
| 管理と開発 | Foundry Owner | ◯ | ◯ | ◯<br>（Foundry&nbsp;User&nbsp;など） |
| 利用 | Foundry Agent Consumer | × | エージェントの呼び出しのみ | × |

**<担当ごとの割り当ての例>**

組織では、担当ごとに、次のようにロールを割り当てる（[MS Learn：Microsoft Foundry のロールベースのアクセス制御 › プロジェクトのエンタープライズ RBAC マッピングのサンプル](https://learn.microsoft.com/ja-jp/azure/foundry/concepts/rbac-foundry#sample-enterprise-rbac-mappings-for-projects)）。

| 担当 | 割り当てるロール | スコープ | 担当する作業 |
|---|---|---|---|
| IT 部門の管理者 | 所有者 | サブスクリプション | Foundry リソースを、社内の標準に適合するように管理する。Foundry リソースの管理者と、開発チームのリーダーに、ロールを割り当てる |
| <span style='white-space:nowrap'>Foundry リソースの管理者</span> | <span style='white-space:nowrap'>Foundry Account Owner</span> | Foundry リソース | モデルのデプロイと、共有する接続(Connection) の作成を担当する。プロジェクトの中の開発は含まない |
| 開発チームのリーダー | <span style='white-space:nowrap'>Foundry Project Manager</span> | Foundry リソース | チームのプロジェクトを作成し、開発する。チームの開発者に、Foundry User を割り当てる |
| 開発者 | ・Foundry User<br>・閲覧者 | ・プロジェクト<br>・Foundry リソース | デプロイ済みのモデルと、作成済みの接続(Connection) を利用して、エージェントを開発する |
| <span style='white-space:nowrap'>エージェントの利用者、</span><br>アプリケーション | <span style='white-space:nowrap'>Foundry Agent Consumer</span> | <span style='white-space:nowrap'>プロジェクト、またはエージェント</span> | エージェントの呼び出しのみを実行する |

- **スコープ**：Foundry のロールは、Foundry リソース、プロジェクトをスコープに指定可能である。サブスクリプションやリソース グループのスコープで割り当てたロールも、継承される
- **マネージド ID への割り当て**：エージェントが外部のリソースを利用する場合は、プロジェクトのマネージド ID に、呼び出し先のリソースのロールを割り当てる

### モデルのデプロイの種類

**モデルのデプロイの種類は、課金と性能の方式と、推論の処理場所の組み合わせで決定される。処理場所に制約がない場合は、Global Standard が基本の選択肢である**。

推論は、モデルがプロンプトを処理し、応答を生成する処理である。各セルの 2 行目は、Azure CLI などで指定する SKU の名前である（[MS Learn：Microsoft Foundry Models の展開の種類 › 展開の種類の比較](https://learn.microsoft.com/ja-jp/azure/foundry/foundry-models/concepts/deployment-types#deployment-type-comparison)）。

| 課金と性能 ＼ 推論の処理場所 | Global | Data Zone | Regional |
|---|---|---|---|
| Standard | Global Standard<br>`GlobalStandard` | Data Zone Standard<br>`DataZoneStandard` | Standard<br>`Standard` |
| Provisioned | Global Provisioned<br>`GlobalProvisionedManaged` | Data Zone Provisioned<br>`DataZoneProvisionedManaged` | Regional Provisioned<br>`ProvisionedManaged` |
| Batch | Global Batch<br>`GlobalBatch` | Data Zone Batch<br>`DataZoneBatch` | ― |

- **課金と性能**
  - Standard：処理したトークンの量に応じた従量課金である
  - Provisioned：処理能力（PTU：Provisioned Throughput Unit）を予約し、安定したスループットを確保する
  - Batch：リクエストをまとめて送信し、24 時間以内に処理する。料金は 50% 割引される
- **推論の処理場所**
  - Global：任意の Azure のリージョンで処理する。新しいモデルは、最初に Global で提供される
  - Data Zone：Microsoft が定義するデータ ゾーン（米国、EU、アジア太平洋）の中で処理する
  - Regional：Foundry リソースと同じ Azure の地域（geography）の中で処理する。日本の場合は、Japan East と Japan West である。モデルの提供は最後である

モデルによって、選択可能な種類は異なる。

## 1.2 設計

### リソースの構成

**1 つの Foundry リソースに、プロジェクトと 3 つのモデルのデプロイを作成し、同じチームの開発者で共有する。トレースは、プロジェクトに関連付けた Application Insights で収集し、Log Analytics ワークスペースに保存する**。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 16, "rankSpacing": 80, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  AI["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>Application Insights</b><br><span style='font-size:13px;color:rgb(73,80,87)'>foundry-fdyagenthandson-appinsights</span></div>"]
  LA["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>Log Analytics ワークスペース</b><br><span style='font-size:13px;color:rgb(73,80,87)'>foundry-fdyagenthandson-logs</span></div>"]
  subgraph FR["<div style='width:772px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b>　<span style='font-size:13px;color:rgb(73,80,87)'>foundry-fdyagenthandson</span></div>"]
    X1@{ shape: anchor }
    P["<div style='text-align:left;white-space:nowrap;min-width:190px;line-height:1.55;padding:4px 8px'><b>プロジェクト</b><br><span style='font-size:13px;color:rgb(73,80,87)'>proj-fdyagenthandson</span></div>"]
    MD["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>モデルのデプロイ</b><br><span style='font-size:13px;color:rgb(73,80,87)'>gpt-6.1-terra</span><br><span style='font-size:13px;color:rgb(73,80,87)'>gpt-5.4-mini</span><br><span style='font-size:13px;color:rgb(73,80,87)'>text-embedding-3-small</span></div>"]
  end
  U["<div style='text-align:left;white-space:nowrap;min-width:130px;line-height:1.55;padding:4px 8px'><b>開発者</b><br>同じチームの複数人</div>"]
  P --> MD
  AI -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>保存</div>" --> LA
  P -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>トレース</div>" --> AI
  P ~~~ X1
  U --> P
  classDef box fill:#ffffff,stroke:#495057
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef none fill:none,stroke:none,opacity:0
  class U box
  class P proj
  class MD fr
  class AI,LA conn
  class X1 none
  style FR fill:#eef1f8,stroke:#0078d4
  linkStyle 4,0,2,1 stroke:#343a40
```

| 設定 | 値 | 理由 |
|---|---|---|
| エージェントのモデル | `gpt-6.1-terra` | 質問への回答と、ツールの選択に利用する |
| ナレッジ ベースのモデル | `gpt-5.4-mini` | 検索の計画（質問の分解、検索先の選択）に利用する。処理が限定的なため、小型のモデルとする |
| 埋め込みモデル | `text-embedding-3-small` | 文書を、意味の近さで検索するために利用する |
| デプロイの種類 | Global Standard | 従量課金で、既定のクォータが最も大きい種類である |
| <span style='white-space:nowrap'>1 分あたりのトークン数の上限</span> | 既定値 | モデルのデプロイを利用する、すべてのエージェントで共有する上限である。利用量に応じて変更する |
| プロジェクト | 1 つ | チームやユース ケースごとに作成する。同じチームの開発者は、モデル、接続(Connection)、トレースを共有し、エージェントを名前で区別する |
| Application Insights、<br>Log Analytics ワークスペース | <span style='white-space:nowrap'>プロジェクトと同時に、自動で作成</span> | 作成の画面の［推奨されるリソースを設定］で作成され、プロジェクトに関連付けられる。名前は、Foundry リソースの名前をもとに決まる |

### ロールの割り当て

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 40, "rankSpacing": 150, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph FR["<div style='width:480px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b>　<span style='font-size:13px;color:rgb(73,80,87)'>foundry-fdyagenthandson</span></div>"]
    R1["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>Foundry User</b><br>エージェントの作成と実行</div>"]
  end
  U["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>開発者</b><br>ユーザー プリンシパル</div>"]
  U <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><span style='display:inline-block;min-width:22px;height:22px;line-height:22px;border-radius:11px;background:rgb(52,58,64);color:white;text-align:center;font-weight:bold;margin-right:8px'>1</span>割り当て</div>" --> R1
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class R1 box
  style FR fill:#eef1f8,stroke:#0078d4
  class U pr
  linkStyle 0 stroke:#343a40,marker-end:none
```

| # | スコープ<br><span style='white-space:nowrap'>（アクセス制御 (IAM) を設定するリソース）</span> | ロール | セキュリティ プリンシパル<br>（割り当て先） | 用途 |
|---|---|---|---|---|
| 1 | Foundry リソース<br>`foundry-fdyagenthandson` | Foundry User | 開発者<br>（ユーザー プリンシパル） | エージェントの作成と実行（データ プレーン） |

Foundry リソースの作成と、モデルのデプロイは、1 回のみ実施する。複数人で利用する場合は、1 名が実施し、#1 のロールを、開発者ごとに割り当てる。

## 1.3 ハンズオン

- Foundry リソースとプロジェクトを作成する
- モデルをデプロイする
- Foundry User を割り当てる
- (テスト) モデルの応答を確認する

### Foundry リソースとプロジェクトを作成する

1. ブラウザーで [Foundry ポータル](https://ai.azure.com) を開き、利用するテナントのアカウントでサインインする。別のテナントが表示される場合は、URL の末尾に `?tid=テナント ID` を付けて開く
2. 左上のプロジェクト名を選択し、［新しいプロジェクトの作成］を選択する。プロジェクトが 1 つもない場合は、最初の画面でプロジェクトの作成を選択する
3. ［詳細オプション］を展開し、次の値を入力して、［作成］を選択する。1 分程度で完了する。完了の画面が表示された後、［始めましょう］を選択する

| 項目 | 値 |
|---|---|
| プロジェクト名 | `proj-fdyagenthandson` |
| Foundry リソース | `foundry-fdyagenthandson`（世界で一意の名前にする。使用済みの場合は、末尾に任意の文字を追加する） |
| リージョン | Japan East |
| サブスクリプション | 利用するサブスクリプション |
| リソース グループ | `rg-fdyagenthandson` |
| 推奨されるリソースを設定 | オン（既定） |

![01-01](images/ch1-01-create-project-marked.png)
*Foundry ポータルの［プロジェクトの作成］の画面。名前、リージョン、リソース グループを入力した状態*

確認：左上に、プロジェクト `proj-fdyagenthandson` が表示される。

［推奨されるリソースを設定］をオンにすると、トレースの保存先となる Application Insights と Log Analytics ワークスペースも作成され、このプロジェクトに関連付けられる。

### モデルをデプロイする

3 つのモデルをデプロイする。最初に、エージェントが利用する `gpt-6.1-terra` をデプロイする。

1. ［ビルド］の画面の左のメニューで［モデル］を選択し、［デプロイ］>［基本モデルをデプロイする］を選択する

![01-02](images/ch1-02-deploy-menu-marked.png)
*Foundry ポータルの［モデル］の画面。デプロイのメニューを開いた状態*

2. 検索ボックスに「gpt-6.1-terra」と入力し、`gpt-6.1-terra` を選択する

![01-03](images/ch1-03-model-catalog-marked.png)
*モデルのカタログの画面。gpt-6.1-terra で検索した結果*

3. 右上の［デプロイ］>［カスタム設定］を選択する

![01-04](images/ch1-04-model-deploy-menu-marked.png)
*モデル gpt-6.1-terra の詳細の画面。デプロイのメニューを開いた状態*

4. 次の値を入力し、［デプロイ］を選択する

| 項目 | 値 | 補足 |
|---|---|---|
| デプロイ名 | `gpt-6.1-terra` | エージェントとコードから、この名前でモデルを指定する |
| デプロイの種類 | グローバル標準<br>（Global Standard） | 従量課金で、既定のクォータが最も大きい種類である |
| 1 分あたりのトークン数レート制限 | 既定値 | モデルのデプロイを利用する、すべてのエージェントで共有する上限である |

![01-05](images/ch1-05-model-deploy-settings-marked.png)
*モデル gpt-6.1-terra のデプロイの画面。デプロイ名、種類、レート制限を設定した状態*

デプロイが完了すると、モデル `gpt-6.1-terra` のプレイグラウンドが表示される。

5. 左のメニューで［モデル］を選択し、同じ手順で、次の 2 つのモデルをデプロイする。設定は、すべて既定値とする

| モデル | デプロイ名 | 用途 |
|---|---|---|
| `gpt-5.4-mini` | `gpt-5.4-mini` | ナレッジ ベースの検索の計画 |
| `text-embedding-3-small` | `text-embedding-3-small` | 文書の検索（埋め込み） |

確認：［モデル］の一覧に、3 つのモデルが表示される。

### Foundry User を割り当てる

エージェントを開発するユーザーに、データ プレーンのロールである Foundry User を割り当てる。所有者と共同作成者は、エージェントの作成と実行の権限を含まないためである。スコープは、Foundry リソース `foundry-fdyagenthandson` とし、リソースの中のすべてのプロジェクトでの開発を許可する（[MS Learn：Microsoft Foundry アーキテクチャ › ロールベースのアクセス制御](https://learn.microsoft.com/ja-jp/azure/foundry/concepts/architecture#role-based-access-control)）。Foundry User を割り当て済みのユーザーには、この手順は不要である。

1. Azure ポータルで Foundry リソース `foundry-fdyagenthandson` を開き、［アクセス制御 (IAM)］を選択して、［追加］>［ロールの割り当ての追加］を選択する

![01-06](images/ch1-06-iam-add-marked.png)
*Azure ポータルの［アクセス制御 (IAM)］の画面。追加のメニューを開いた状態*

2. 「Foundry User」で検索し、［Foundry User］を選択して、［次へ］を選択する

![01-07](images/ch1-07-iam-role-marked.png)
*［ロールの割り当ての追加］の［ロール］の画面。Foundry User を選択した状態*

3. ［メンバーを選択する］でユーザーを選択し、［レビューと割り当て］を 2 回選択する

![01-08](images/ch1-08-iam-member-marked.png)
*［ロールの割り当ての追加］の［メンバー］の画面。メンバーを選択する前の状態*

確認：［アクセス制御 (IAM)］の［ロールの割り当て］に、ユーザーと Foundry User が表示される。割り当てたロールの反映には、数分かかる場合がある。

### (テスト) モデルの応答を確認する

1. 左のメニューで［モデル］を選択し、一覧の `gpt-6.1-terra` を選択して、プレイグラウンドを開く
2. ［ツール］の［Web 検索］の［⋮］>［削除］を選択する。Web 検索は既定で有効になっているため、モデルだけの応答を確認する目的で無効にする

![01-13](images/ch1-13-playground-remove-web-marked.png)
*モデル gpt-6.1-terra のプレイグラウンドの画面。Web 検索のメニューを開いた状態*

3. 右のチャットの入力欄に、次の質問を入力して送信する

```text
AI エージェントとは何ですか。1 文で説明してください。
```

![01-14](images/ch1-14-playground-answer-marked.png)
*モデル gpt-6.1-terra のプレイグラウンドの画面。質問への回答が表示された状態*

確認：1 文の回答が表示される。回答の下に、モデルの名前、所要時間、トークン数（例：86t）が表示される。

# 2. Prompt Agent の作成

モデルに指示プロンプトを設定し、IT ヘルプデスクのエージェントを作成する。この時点ではツールを保持しないため、社内の規則に関する質問には回答しないことを確認する。作成したエージェントを、Python SDK からも呼び出す。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:4px solid rgb(224,49,49);padding:4px 9px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#e03131,stroke-width:3px
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

- [2.1 基礎知識](#21-基礎知識)
  - [Prompt Agent と Hosted Agent](#prompt-agent-と-hosted-agent)
- [2.2 設計](#22-設計)
  - [指示プロンプト](#指示プロンプト)
  - [Python SDK による呼び出し](#python-sdk-による呼び出し)
- [2.3 ハンズオン](#23-ハンズオン)
  - [エージェントを作成する](#エージェントを作成する)
  - [(テスト) エージェントの応答を確認する](#テスト-エージェントの応答を確認する)
  - [Azure CLI でサインインする](#azure-cli-でサインインする)
  - [.env を作成する](#env-を作成する)
  - [(テスト) Python SDK でエージェントを呼び出す](#テスト-python-sdk-でエージェントを呼び出す)

## 2.1 基礎知識

### Prompt Agent と Hosted Agent

**Foundry のエージェントには、Foundry ポータルの画面で設定して作成する Prompt Agent と、コードで実装する Hosted Agent がある**。どちらも、モデル、指示プロンプト、ツールで構成する。Hosted Agent は、これに加えて、独自の処理をコードで実装可能である。どちらも Foundry が実行を管理し、同じ形式（Responses API）で呼び出す（[MS Learn：Microsoft Foundry のエージェント › エージェントの種類を比較する](https://learn.microsoft.com/ja-jp/azure/foundry/agents/overview#compare-agent-types)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 34, "rankSpacing": 60, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  D1["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>Foundry ポータルの画面で設定</b><br>コードは不要</div>"]
  D2["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>コードで実装してデプロイ</b><br>Microsoft Agent Framework など</div>"]
  subgraph FD["<div style='width:876px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry のプロジェクト</b></div>"]
    PA["<div style='text-align:left;white-space:nowrap;min-width:790px;padding:4px 6px 6px 6px;line-height:1.5'><b>Prompt Agent</b>　設定に従って、Foundry が処理を進める<div style='display:flex;gap:8px;margin-top:8px'><div style='border:1px solid rgb(73,80,87);background:rgb(255,255,255);padding:4px 14px'>指示プロンプト</div><div style='border:1px solid rgb(73,80,87);background:rgb(255,255,255);padding:4px 14px'>モデル</div><div style='border:1px solid rgb(73,80,87);background:rgb(255,255,255);padding:4px 14px'>ツール</div></div></div>"]
    HA["<div style='text-align:left;white-space:nowrap;min-width:790px;padding:4px 6px 6px 6px;line-height:1.5'><b>Hosted Agent</b>　コードに従って、処理を進める<div style='display:flex;gap:8px;margin-top:8px'><div style='border:1px solid rgb(73,80,87);background:rgb(255,255,255);padding:4px 14px'>指示プロンプト</div><div style='border:1px solid rgb(73,80,87);background:rgb(255,255,255);padding:4px 14px'>モデル</div><div style='border:1px solid rgb(73,80,87);background:rgb(255,255,255);padding:4px 14px'>ツール</div><div style='border:1px solid rgb(232,89,12);background:rgb(255,244,230);padding:4px 14px'><b>独自の処理</b>：分岐、複数のエージェントの連携 など</div></div></div>"]
  end
  subgraph C["<div style='width:280px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>利用者、アプリケーション</b></div>"]
    C1["<div style='text-align:center;white-space:nowrap;min-width:190px;line-height:1.55;padding:4px 8px'>Responses API で呼び出し</div>"]
    C2["<div style='text-align:center;white-space:nowrap;min-width:190px;line-height:1.55;padding:4px 8px'>Responses API で呼び出し</div>"]
  end
  D1 --> PA
  D2 --> HA
  PA <--> C1
  HA <--> C2
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class D1,D2,C1,C2 box
  class PA,HA blue
  style FD fill:#ffffff,stroke:#5b9bd5
  style C fill:#f8f9fa,stroke:#868e96
  linkStyle 0,1 stroke:#343a40
  linkStyle 2,3 stroke:#343a40,marker-end:none
```

- **Prompt Agent**：指示プロンプト、モデル、ツールを、Foundry ポータルの画面で設定して作成する。コードは不要で、短時間で作成可能である。処理の流れは Foundry が制御し、モデルが、ツールの利用を判断して回答する。質問への回答や、短期間での検証に適する
- **Hosted Agent**：指示プロンプト、モデル、ツールに加えて、独自の処理（条件による分岐、複数のエージェントの連携、外部のシステムとの連携など）を、コードで実装する。コードを Foundry にデプロイし、実行環境、エンドポイント、スケーリングは、Foundry が管理する。処理の順序をコードで制御する場合や、複雑な処理に適する

## 2.2 設計

### 指示プロンプト

**ツールを追加せず、モデルと指示プロンプトのみで作成する**。指示プロンプトは、次の内容とする。

```text
あなたは、社内の IT ヘルプデスクのエージェントです。
- 日本語で、簡潔に回答する。
- 社内の規則は、検索で得た情報だけを根拠に回答する。情報がない場合は、推測せずに「社内の情報がないため、回答できません」と回答する。
- 情報を検索した場合は、回答の最後に「出典：」として、文書名またはページの URL を示す。
```

- **検索で得た情報だけを根拠に回答する**：モデルは、社内の規則を学習していない。学習済みの知識による、推測の回答を防止する
- **情報がない場合の回答の文を指定する**：回答が不可であることを、利用者が判断可能な形で伝える
- **回答の最後に出典を示す**：利用者が、回答の根拠を元の文書で確認可能にする

既定で有効な Web 検索は、削除する。社内の規則に関する質問に、Web の情報で回答することを防止するためである。

### Python SDK による呼び出し

**Foundry のエージェントは、ポータルのチャットに加えて、アプリケーションのコードから呼び出す**。`src/02-prompt-agent/invoke.py` は、エージェントに質問を送信し、回答を表示するスクリプトである。

```python
# src/02-prompt-agent/invoke.py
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
```

- **認証**：`DefaultAzureCredential` は、API キーを利用せず、Microsoft Entra ID で認証するクラスである。端末では、Azure CLI でサインインしたユーザーの ID を利用する
- **呼び出しの形式**：Prompt Agent と Hosted Agent は、同じ形式（Responses API）で呼び出す
- **プロキシ**：`DefaultHttpxClient` を指定し、OS のプロキシの設定を利用する。指定しない場合は、プロキシの設定が利用されず、プロキシを経由する社内ネットワークでは、接続がタイムアウトする

## 2.3 ハンズオン

- エージェントを作成する
- (テスト) エージェントの応答を確認する
- Azure CLI でサインインする
- .env を作成する
- (テスト) Python SDK でエージェントを呼び出す

### エージェントを作成する

1. 左のメニューで［エージェント］を選択し、［新しいエージェント］>［エージェントの構築］を選択する。モデルのプレイグラウンドの変更の保存を確認する画面が表示された場合は、［保存せずに終了］を選択する

![02-01](images/ch2-01-new-agent-marked.png)
*Foundry ポータルの［エージェント］の画面。新しいエージェントのメニューを開いた状態*

2. エージェント名に `helpdesk-prompt` を入力し、［エージェントを作成してプレイグラウンドを開く］を選択する

![02-02](images/ch2-02-agent-name-marked.png)
*［エージェントの作成］の画面。エージェント名を入力した状態*

3. ［モデル］で `gpt-6.1-terra` を選択し、［手順］に、設計の節の指示プロンプトの全文を入力する

![02-03](images/ch2-03-agent-settings-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。モデルと指示プロンプトを設定した状態*

4. ［ツール］の［Web 検索］の［⋮］>［削除］を選択する。社内の規則に関する質問に、Web の情報で回答することを防止するためである

![02-04](images/ch2-04-remove-web-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。Web 検索のメニューを開いた状態*

5. 右上の［保存］を選択する

確認：エージェント名の右に緑色のチェック マークが表示され、［バージョン］の番号が増える。状態が不明と表示された場合は、［再試行］を選択する。

### (テスト) エージェントの応答を確認する

右のチャットで、次の 2 つの質問を順に送信する。

```text
PC の TPM とは何ですか。1 文で説明してください。
```

```text
1 台 350,000 円の開発用の PC を購入する場合の、必要な承認と、申請の期限を教えてください。
```

![02-05](images/ch2-05-agent-answer-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。2 つ目の質問に、回答が不可であることを示した状態*

確認：次の結果になる。

| 質問 | 結果 | 理由 |
|---|---|---|
| PC の TPM | 1 文で説明する | 一般的な知識であり、モデルが学習済みである |
| PC の購入に必要な承認と期限 | 「社内の情報がないため、回答できません」と回答する | 社内の文書を参照する手段がなく、根拠となる情報がない |

モデルの回答の文言は、実行のたびに異なる。以降の確認では、文言の一致ではなく、内容（数値、判定、出典）を確認する。

### Azure CLI でサインインする

1. VS Code のターミナルで、利用するテナントを指定して、Azure CLI でサインインする。サブスクリプションの一覧が表示された場合は、利用するサブスクリプションの番号を入力する

```bash
az login --tenant <テナント ID>
```

Windows では、ブラウザーの代わりに、アカウントを選択する画面（Web アカウント マネージャー）が表示される（[MS Learn：Azure CLI を使用して対話形式で Azure にサインインする › Windows で Web アカウント マネージャー (WAM) を使用してサインインする](https://learn.microsoft.com/ja-jp/cli/azure/authenticate-azure-cli-interactively#sign-in-with-web-account-manager-wam-on-windows)）。画面が表示されない場合や、「User cancelled」のエラーで終了する場合は、`--use-device-code` を追加する。ターミナルに表示された URL をブラウザーで開き、表示されたコードを入力して、サインインする。

```bash
az login --tenant <テナント ID> --use-device-code
```

2. サインインしたアカウントとサブスクリプションを確認する

```bash
az account show --query "{user:user.name, subscription:name}"
```

### .env を作成する

1. 設定の見本を複製し、`.env` を作成する

```bash
cp .env.example .env
```

2. `.env` を VS Code で開く。Foundry ポータルの［ホーム］で、プロジェクトの［プロジェクト エンドポイント］をコピーし、`FOUNDRY_PROJECT_ENDPOINT` の値を、コピーした値に書き換えて保存する

![02-06](images/ch2-06-project-endpoint-marked.png)
*Foundry ポータルの［ホーム］の画面。プロジェクトのエンドポイントが表示された状態*

書き換えた後の `.env` は、次のとおりである。`<モデルのデプロイ名>` などの値は、Hosted Agent を実装する際に書き換える。

```text
# プロジェクトのエンドポイント（Foundry ポータルの［ホーム］の［プロジェクト エンドポイント］）
FOUNDRY_PROJECT_ENDPOINT=https://foundry-fdyagenthandson.services.ai.azure.com/api/projects/proj-fdyagenthandson

# Hosted Agent が利用する、モデルのデプロイと Toolbox の名前
MODEL_DEPLOYMENT_NAME=<モデルのデプロイ名>
TOOLBOX_NAME=<Toolbox の名前>

# 作成する Hosted Agent の名前（エージェント、Workflow）
HOSTED_AGENT_NAME=<Hosted Agent の名前>
WORKFLOW_AGENT_NAME=<Workflow の名前>

# 端末で実行するための設定（変更は不要）
AZURE_TOKEN_CREDENTIALS=AzureCliCredential
OTEL_SDK_DISABLED=true
```

| 項目 | 用途 | 書き換え |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT` | エージェント、モデル、Toolbox の呼び出し先 | この手順で書き換える |
| `MODEL_DEPLOYMENT_NAME`、`TOOLBOX_NAME` | Hosted Agent が利用する、モデルのデプロイと Toolbox | Hosted Agent を実装する際に書き換える |
| `HOSTED_AGENT_NAME`、`WORKFLOW_AGENT_NAME` | 作成する Hosted Agent の名前 | Hosted Agent、Workflow を実装する際に書き換える |
| `AZURE_TOKEN_CREDENTIALS` | 端末での認証を、Azure CLI のサインインに限定する | 不要 |
| `OTEL_SDK_DISABLED` | 端末での、実行の記録（トレース）の画面への出力を無効にする | 不要 |

確認：`.env` のエンドポイントの末尾が、プロジェクト名である。

### (テスト) Python SDK でエージェントを呼び出す

次のコマンドを実行する。`helpdesk-prompt` は、作成した Prompt Agent の名前である。仮想環境が有効であること（プロンプトの先頭に `(.venv)` が表示されていること）を、事前に確認する。

```bash
python src/02-prompt-agent/invoke.py helpdesk-prompt "PC の TPM とは何ですか。1 文で説明してください。"
```

確認：ポータルのチャットと同じ内容の回答が表示される。

```text
TPM（Trusted Platform Module）は、暗号鍵などを安全に保管し、PC のセキュリティ機能を支える部品です。
```

# 3. ツールの追加

Prompt Agent `helpdesk-prompt` に、Code Interpreter と Microsoft Learn MCP Server を追加する。PC の台帳（CSV）の集計と、MS Learn（Microsoft の製品の技術文書のサイト）の検索を実行する。この時点では、ツールをエージェントに直接追加する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:4px solid rgb(224,49,49);padding:9px 18px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style LEARN stroke:#e03131,stroke-width:4px
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#e03131,stroke-width:3px
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

- [3.1 基礎知識](#31-基礎知識)
  - [ツールとは](#ツールとは)
  - [ツールの種類](#ツールの種類)
  - [ツールの承認](#ツールの承認)
- [3.2 設計](#32-設計)
  - [追加するツール](#追加するツール)
- [3.3 ハンズオン](#33-ハンズオン)
  - [Code Interpreter を追加する](#code-interpreter-を追加する)
  - [Microsoft Learn MCP Server を追加する](#microsoft-learn-mcp-server-を追加する)
  - [(テスト) Code Interpreter を呼び出す](#テスト-code-interpreter-を呼び出す)
  - [(テスト) Microsoft Learn MCP Server を呼び出す](#テスト-microsoft-learn-mcp-server-を呼び出す)

## 3.1 基礎知識

### ツールとは

**ツールは、モデルに、外部の情報の取得と、処理の実行の手段を追加する。ツールを呼び出すかどうかと、ツールに渡す引数は、モデルが判断する**。モデルは、指示プロンプト、質問、ツールの名前と説明をもとに、利用するツールを選択する。ツールの実行の結果はモデルに返却され、モデルは結果をもとに回答を作成する。1 つの質問に対して、複数のツールを、複数回呼び出す場合がある。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 26, "rankSpacing": 60, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph U["<div style='width:160px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>利用者</b></div>"]
    U1["<div style='text-align:center;white-space:nowrap;min-width:70px;line-height:1.55;padding:4px 8px'>質問</div>"]
    U2["<div style='text-align:center;white-space:nowrap;min-width:70px;line-height:1.55;padding:4px 8px'>回答</div>"]
  end
  subgraph AG["<div style='width:1251px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>エージェント</b></div>"]
    subgraph WM[" "]
    subgraph M["<div style='width:345px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>モデル</b></div>"]
      M1["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'>利用するツールと、渡す引数を判断</div>"]
      M2["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'>実行の結果をもとに、回答を作成</div>"]
    end
    end
    subgraph WT[" "]
    subgraph T["<div style='width:430px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ツール</b></div>"]
      T1["<div style='text-align:left;white-space:nowrap;min-width:340px;line-height:1.55;padding:4px 8px'>処理を実行<br>・<b>組み込みツール</b>：Foundry が実行<br>・<b>MCP サーバーのツール</b>：MCP サーバーが実行<br>・<b>関数ツール</b>：自身のコードが実行</div>"]
      T2["<div style='text-align:left;white-space:nowrap;min-width:340px;line-height:1.55;padding:4px 8px'>実行の結果を返却</div>"]
    end
    end
  end
  U1 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>1. 質問<br><span style='font-size:13px;color:rgb(73,80,87)'>例：東京の天気は</span></div>" --> M1
  M1 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>2. ツールの名前と引数<br><span style='font-size:13px;color:rgb(73,80,87)'>例：get_weather（city：東京）</span></div>" --> T1
  U2 <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>4. 回答<br><span style='font-size:13px;color:rgb(73,80,87)'>例：東京は晴れです</span></div>" --> M2
  M2 <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>3. 実行の結果<br><span style='font-size:13px;color:rgb(73,80,87)'>例：晴れ、18 ℃</span></div>" --> T2
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class U1,U2,M1,M2,T1,T2 box
  style AG fill:#ffffff,stroke:#5b9bd5
  style WM fill:none,stroke:none
  style WT fill:none,stroke:none
  style M fill:#e7f5ff,stroke:#1971c2
  style U fill:#f8f9fa,stroke:#868e96
  style T fill:#f8f9fa,stroke:#868e96
  linkStyle 0,1 stroke:#343a40
  linkStyle 2,3 stroke:#343a40,marker-end:none
```

### ツールの種類

ツールは、処理を実行する場所で、3 種類に分かれる（[MS Learn：Microsoft Foundry のエージェント › ツールと Toolbox](https://learn.microsoft.com/ja-jp/azure/foundry/agents/overview#tools-and-toolboxes)）。

- **組み込みツール**：Foundry が実行するツールである。Code Interpreter は、モデルが作成した Python のコードを、隔離された実行環境（サンドボックス）で実行する。データの集計、計算、グラフの作成に利用する。モデルの利用料金とは別に、実行環境の料金が発生する
- **MCP サーバーのツール**：Foundry の外の MCP サーバーが実行するツールである。MCP（Model Context Protocol）は、エージェントがツールを呼び出すための、共通の規格である。MCP サーバーは、提供するツールの一覧と説明を公開し、呼び出しを受けて処理を実行する。規格が共通のため、同じ MCP サーバーを、異なるエージェントや製品から利用可能である
- **関数ツール**：自身のコードで実装した関数を、ツールとして追加する方法である。関数は、エージェントを実装したコード、または呼び出し元のアプリケーションの中で実行される

### ツールの承認

**MCP サーバーのツールには、呼び出しの前に、利用者の承認を求める設定（Human-in-the-loop）が可能である**。データの書き込みやリソースの変更を伴うツールは、承認を必須とする。参照のみのツールは、自動承認とする。承認を求める設定のツールを、SDK から呼び出した場合は、回答の代わりに、承認のリクエスト（`mcp_approval_request`）が返却される。

## 3.2 設計

### 追加するツール

**Prompt Agent `helpdesk-prompt` に、組み込みツールの Code Interpreter と、公開の MCP サーバーである Microsoft Learn MCP Server を追加する**。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 84, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph PJ["<div style='width:762px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b>　<span style='font-size:13px;color:rgb(73,80,87)'>proj-fdyagenthandson</span></div>"]
    PA["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>Prompt Agent</b><br><span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-prompt</span></div>"]
    CI["<div style='text-align:left;white-space:nowrap;min-width:330px;line-height:1.55;padding:4px 8px'><b>組み込みツール</b>：Foundry が実行<br>Code Interpreter<br>添付するファイル：pc-inventory.csv</div>"]
    ML["<div style='text-align:left;white-space:nowrap;min-width:330px;line-height:1.55;padding:4px 8px'><b>MCP サーバーのツール</b>：MCP サーバーが実行<br>Microsoft Learn MCP server<br>認証：なし　承認：常に承認</div>"]
  end
  LM["<div style='text-align:left;white-space:nowrap;min-width:290px;line-height:1.55;padding:4px 8px'><b>Microsoft Learn MCP Server</b><br><span style='font-size:13px;color:rgb(73,80,87)'>https://learn.microsoft.com/api/mcp</span><br>MS Learn の検索を提供</div>"]
  PA --> CI
  PA --> ML
  ML -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>MCP</div>" --> LM
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef ext fill:#f8f9fa,stroke:#868e96
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class PA box
  class CI,ML yel
  class LM ext
  style PJ fill:#ffffff,stroke:#5b9bd5
  linkStyle 0,1,2 stroke:#343a40
```

| ツール | 設定 | 用途 |
|---|---|---|
| Code Interpreter | `pc-inventory.csv` を添付 | 部署ごとの PC の台数を、モデルの推測ではなく、コードの実行で集計する |
| Microsoft Learn MCP Server | URL：`https://learn.microsoft.com/api/mcp`<br>認証：なし<br>承認：常に承認 | MS Learn を検索する。参照のみのツールのため、承認の確認を省略する |

## 3.3 ハンズオン

- Code Interpreter を追加する
- Microsoft Learn MCP Server を追加する
- (テスト) Code Interpreter を呼び出す
- (テスト) Microsoft Learn MCP Server を呼び出す

### Code Interpreter を追加する

1. Prompt Agent `helpdesk-prompt` のプレイグラウンドで、［ツール］の［追加］を選択し、［コード インタープリター］をオンにする

![03-01](images/ch3-01-add-tool-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。ツールの追加のメニューを開いた状態*

2. ［コード インタープリター］の［⋮］>［編集］を選択する

![03-02](images/ch3-02-edit-code-interpreter-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。コード インタープリターのメニューを開いた状態*

3. ［ファイルの参照］を選択し、教材の `src/03-tools/pc-inventory.csv` を選択する。［状態］が［成功］になった後、［アタッチ］を選択する。［失敗］と表示された場合は、［キャンセル］を選択し、時間をおいて再度アップロードする

![03-03](images/ch3-03-upload-csv-marked.png)
*［ファイルのアップロード］の画面。pc-inventory.csv のアップロードが完了した状態*

4. 右上の［保存］を選択する

`pc-inventory.csv` は、架空の会社の PC の台帳（20 台）である。資産番号、部署、区分、購入日、金額を記録している。チャットの入力欄に添付可能なファイルは画像と PDF のため、CSV はツールに添付する。

### Microsoft Learn MCP Server を追加する

> [!NOTE]
> **解説：Microsoft Learn MCP Server**
>
> Microsoft Learn MCP Server は、MS Learn の検索と、ページの取得を提供する、公開の MCP サーバーである。認証は不要で、無料で利用可能である（[MS Learn：Microsoft Learn MCP Server の概要 › 可用性と料金](https://learn.microsoft.com/ja-jp/training/support/mcp#availability-and-pricing)）。

1. ［ツール］の［追加］>［ツールの追加］を選択する
2. ［カタログ］のタブで「Microsoft Learn」と検索し、［Microsoft Learn MCP server］を選択して、［作成］を選択する

![03-06](images/ch3-06-catalog-marked.png)
*［ツールの選択］の［カタログ］の画面。Microsoft Learn MCP server を選択した状態*

3. URL が `https://learn.microsoft.com/api/mcp`、認証が［非認証］であることを確認し、［接続］を選択する

![03-07](images/ch3-07-connect-mcp-marked.png)
*Microsoft Learn MCP server の追加の画面。URL と認証に、既定の値が入力された状態*

4. 右上の［保存］を選択する

### (テスト) Code Interpreter を呼び出す

1. チャットの右上の［新しいチャット］（+ の記号）を選択し、次の質問を送信する

```text
pc-inventory.csv を集計し、2026 年 12 月 1 日の時点で、購入から 4 年以上が経過した PC の台数を、部署ごとの表にしてください。あわせて、購入した年ごとの台数の棒グラフを、画像で作成してください。
```

![03-04](images/ch3-04-csv-answer-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。部署ごとの集計の表と、グラフのファイルが表示された状態*

2. 回答の下に表示された画像のファイル名（例：`pc_purchase_year.png`）を選択し、グラフを表示する

<img src="images/ch3-05-chart.png" alt="03-05" style="width:440px"><br>*Code Interpreter が作成した、購入した年ごとの台数の棒グラフ*

確認：台数が次の値と一致する。値はモデルの推測ではなく、Python のコードの実行の結果である。

| 部署 | 4 年以上が経過した PC |
|---|---|
| 開発部 | 4 台 |
| 営業部 | 3 台 |
| 人事部 | 1 台 |
| 合計 | 8 台 |

### (テスト) Microsoft Learn MCP Server を呼び出す

1. 新しいチャットで、次の質問を送信する

```text
Windows 11 の最小要件のうち、メモリ、ストレージ、TPM の条件を教えてください。MS Learn を検索して回答してください。
```

2. 承認の確認が表示される。呼び出すツールの名前と引数を確認し、［承認］>［すべての Microsoft Learn MCP server ツールを常に承認する］を選択する。実行中の会話で再度確認が表示された場合は、［1 回承認する］を選択する

![03-08](images/ch3-08-approve-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。ツールの呼び出しの承認のメニューを開いた状態*

![03-09](images/ch3-09-mcp-answer-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。MS Learn にもとづく回答が表示された状態*

確認：メモリは 4 GB 以上、ストレージは 64 GB 以上、TPM はバージョン 2.0 であることと、参照したページへのリンクが表示される。常に承認する設定は、エージェントの新しいバージョンとして保存される。以降は、チャットと Python SDK のどちらから呼び出した場合も、承認の確認なしで、ツールが実行される。

# 4. トレースの確認

PC の台帳の集計の実行の記録（トレース）を開き、回答が表示されるまでの処理を確認する。以降の章でも、動作の確認にトレースを利用する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style AI stroke:#e03131,stroke-width:4px
  style LA stroke:#e03131,stroke-width:4px
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#e03131,stroke-width:3px,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#e03131,stroke-width:3px
```

- [4.1 基礎知識](#41-基礎知識)
  - [トレースとは](#トレースとは)
  - [トレースの保存先](#トレースの保存先)
- [4.2 設計](#42-設計)
  - [確認する対象と内容](#確認する対象と内容)
- [4.3 ハンズオン](#43-ハンズオン)
  - [(テスト) エージェントのトレースを確認する](#テスト-エージェントのトレースを確認する)

## 4.1 基礎知識

### トレースとは

**トレースは、1 回のリクエストに対する処理の記録で、複数のスパンで構成する**。1 つのスパンが、1 つの処理（モデルの呼び出し、ツールの実行など）に対応し、開始と終了の時刻、入力、出力を記録する（[MS Learn：エージェント トレースの概要 › 主要な概念をトレースする](https://learn.microsoft.com/ja-jp/azure/foundry/observability/concepts/trace-agent-concept#trace-key-concepts)）。トレースは、次の調査に利用する。

- **回答の根拠**：どのツールを呼び出し、どのような結果を得たか
- **所要時間**：どの処理に時間がかかったか
- **費用**：何トークンを利用したか

### トレースの保存先

**Foundry は、プロジェクトに関連付けた Application Insights に、トレースを送信する。Application Insights は、受信したデータを、関連付けた Log Analytics ワークスペースに保存する**。Foundry ポータルの［トレース］の画面は、Application Insights を通して、Log Analytics ワークスペースに保存されたデータを照会する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 40, "rankSpacing": 70, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  TR["<div style='text-align:left;white-space:nowrap;padding:4px 6px 6px 6px;line-height:1.5'><b>トレース</b>：1 回のリクエストに対する、処理の記録<div style='margin-top:8px;border:1px solid rgb(73,80,87);background:rgb(255,255,255);padding:8px 12px'><div style='display:flex;align-items:center;height:26px'><div style='width:210px;padding-left:0px;box-sizing:border-box'><b>エージェントの呼び出し</b></div><div style='width:330px'><div style='margin-left:0px;width:330px;height:12px;background:rgb(134,142,150)'></div></div></div><div style='display:flex;align-items:center;height:26px'><div style='width:210px;padding-left:16px;box-sizing:border-box'>モデルの呼び出し</div><div style='width:330px'><div style='margin-left:0px;width:40px;height:12px;background:rgb(77,171,247)'></div></div></div><div style='display:flex;align-items:center;height:26px'><div style='width:210px;padding-left:16px;box-sizing:border-box'>ツールの実行</div><div style='width:330px'><div style='margin-left:44px;width:90px;height:12px;background:rgb(255,169,77)'></div></div></div><div style='display:flex;align-items:center;height:26px'><div style='width:210px;padding-left:16px;box-sizing:border-box'>モデルの呼び出し</div><div style='width:330px'><div style='margin-left:138px;width:40px;height:12px;background:rgb(77,171,247)'></div></div></div><div style='display:flex;align-items:center;height:26px'><div style='width:210px;padding-left:16px;box-sizing:border-box'>ツールの実行</div><div style='width:330px'><div style='margin-left:182px;width:80px;height:12px;background:rgb(255,169,77)'></div></div></div><div style='display:flex;align-items:center;height:26px'><div style='width:210px;padding-left:16px;box-sizing:border-box'>モデルの呼び出し</div><div style='width:330px'><div style='margin-left:266px;width:64px;height:12px;background:rgb(77,171,247)'></div></div></div></div><div style='margin-top:8px'><b>スパン</b>：1 つの処理の記録（開始と終了の時刻、入力、出力、トークン数）</div></div>"]
  PT["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>Foundry ポータル</b><br>［トレース］の画面</div>"]
  AI["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>Application Insights</b><br>トレースの受信と、照会の受け付け</div>"]
  LA["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>Log Analytics ワークスペース</b><br>トレースのデータの保存先</div>"]
  TR -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>送信</div>" --> AI
  PT -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>照会</div>" --> AI
  AI -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>保存、読み取り</div>" --> LA
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  class TR blue
  class PT box
  class AI,LA conn
  linkStyle 0,2 stroke:#343a40
  linkStyle 1 stroke:#343a40
```

- **閲覧に必要なロール**：トレースの照会には、Application Insights に対する、ログの読み取りのロール（Log Analytics 閲覧者など）が必要である（[MS Learn：Microsoft Foundry でトレースを設定する › 前提条件](https://learn.microsoft.com/ja-jp/azure/foundry/observability/how-to/trace-agent-setup#prerequisites)）
- **保持期間と料金**：Application Insights と、Log Analytics ワークスペースの設定に従う
- **記録される内容**：質問と回答の本文、ツールの引数と結果が記録される。機密情報を扱う場合は、トレースの閲覧の権限と保持期間を、ログと同じ基準で管理する

## 4.2 設計

### 確認する対象と内容

**Prompt Agent `helpdesk-prompt` が `pc-inventory.csv` を集計した際のトレースを確認する**。ツールの選択、Python のコードの実行、回答の作成の流れが、1 つのトレースに記録されているためである。

| 確認する内容 | 確認する場所 |
|---|---|
| Code Interpreter を複数回実行している（列の確認、集計、グラフの作成） | ［ツールの実行］の数と、それぞれの［入力］ |
| 集計の値が、Python の実行の結果である | 集計を実行した［ツールの実行］の［出力］ |
| 最も時間のかかった処理 | 各スパンの右の所要時間 |

## 4.3 ハンズオン

- (テスト) エージェントのトレースを確認する
  - エージェントに渡された指示プロンプトと質問を確認する
  - Code Interpreter で実行された Python のコードと結果を確認する

### (テスト) エージェントのトレースを確認する

1. Prompt Agent `helpdesk-prompt` の画面で、［トレース］のタブを選択する
2. 台帳の集計の質問を送信した時刻の行の［トレース ID］を選択する

![04-01](images/ch4-01-trace-list-marked.png)
*Prompt Agent helpdesk-prompt の［トレース］の画面。実行ごとの状態、期間、トークン数が表示された状態*

一覧には、実行ごとの所要時間（期間）、入力のトークン数（受信）、出力のトークン数（送信）、推定の費用が表示される。チャットの回答の下の［トレース］を選択しても、その回答のトレースを開くことが可能である。

3. ［エージェントの呼び出し］を選択し、右の［入力 + 出力］で、エージェントに渡された指示プロンプトと質問を確認する

![04-02](images/ch4-02-trace-detail-marked.png)
*トレースの詳細の画面。エージェントの呼び出しを選択し、指示プロンプトと質問が表示された状態*

4. 最初の［ツールの実行］を選択し、実行された Python のコードと結果を確認する

![04-03](images/ch4-03-trace-tool-marked.png)
*トレースの詳細の画面。最初のツールの実行を選択し、Python のコードと出力が表示された状態*

確認：Code Interpreter が複数回実行され、集計の値が、Python の実行の結果として出力されている。ツールの実行の回数は、実行のたびに異なる場合がある。

# 5. ナレッジの追加（Foundry IQ）

架空の会社の PC 購入ガイドライン（PDF）と MS Learn を Foundry IQ に登録し、Prompt Agent `helpdesk-prompt` から検索する。社内の情報がないため回答が不可であった質問に、出典つきで回答することを確認する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TKB stroke:#e03131,stroke-width:4px
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#e03131,stroke-width:4px
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#e03131,stroke-width:3px
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#e03131,stroke-width:3px
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

- [5.1 基礎知識](#51-基礎知識)
  - [Microsoft IQ](#microsoft-iq)
  - [Foundry IQ](#foundry-iq)
  - [接続(Connection) と認証](#接続connection-と認証)
- [5.2 設計](#52-設計)
  - [ナレッジと認証の構成](#ナレッジと認証の構成)
  - [ロールの割り当て](#ロールの割り当て-2)
- [5.3 ハンズオン](#53-ハンズオン)
  - [Foundry IQ のリソースを作成する](#foundry-iq-のリソースを作成する)
  - [マネージド ID を有効にする](#マネージド-id-を有効にする)
  - [検索インデックス データ閲覧者を割り当てる](#検索インデックス-データ閲覧者を割り当てる)
  - [ナレッジ ベースを作成する](#ナレッジ-ベースを作成する)
  - [エージェントに追加する](#エージェントに追加する)
  - [(テスト) ナレッジ ベースを検索する](#テスト-ナレッジ-ベースを検索する)

## 5.1 基礎知識

### Microsoft IQ

**Microsoft IQ は、エージェントに、組織の文脈を提供する 4 つの IQ（Work IQ、Fabric IQ、Foundry IQ、Web IQ）の総称である。Foundry IQ は、ポリシーや手順などの、組織の文書の知識を担当する**（[MS Learn：Microsoft IQ のドキュメント](https://learn.microsoft.com/ja-jp/microsoft-iq/)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"rankSpacing": 40, "padding": 8, "wrappingWidth": 240, "minNodeWidth": 0}}}%%
flowchart LR
  A["<div style='text-align:left'><b>Copilot・エージェント</b><br>原因の説明、<br>次の行動の推奨と実行</div>"]
  subgraph MIQ["Microsoft IQ"]
    direction TB
    W["<div style='text-align:left'><b>Work IQ</b><br>人がどう働いているか</div>"]
    F["<div style='text-align:left'><b>Fabric IQ</b><br>業務がどういう状態か</div>"]
    FO["<div style='text-align:left'><b>Foundry IQ</b><br>組織が何を知っているか</div>"]
    WB["<div style='text-align:left'><b>Web IQ</b><br>社外で今何が起きているか</div>"]
  end
  subgraph SRC["情報源"]
    direction TB
    S1["<div style='text-align:left'><b>Microsoft 365</b><br>メール・会議・チャット・<br>ファイル・組織の関係</div>"]
    S2["<div style='text-align:left'><b>OneLake</b><br>Lakehouse・Eventhouse・<br>セマンティック モデル</div>"]
    S3["<div style='text-align:left'><b>社内の文書</b><br>SharePoint・Blob Storage・<br>検索インデックス</div>"]
    S4["<div style='text-align:left'><b>公開 Web</b><br>ページ・ニュース・<br>画像・動画</div>"]
  end
  A --> W
  A --> F
  A --> FO
  A --> WB
  W --> S1
  F --> S2
  FO --> S3
  WB --> S4
  classDef box fill:#ffffff,stroke:#495057
  class S1,S2,S3,S4,W,F,FO,WB,A box
  style SRC fill:none,stroke:none
  style MIQ fill:#e7f5ff,stroke:#1971c2
```

### Foundry IQ

**Foundry IQ では、エージェントは、ナレッジ ベースに質問を送信する。1 つのナレッジ ベースには、複数のナレッジ ソースを登録可能である。ナレッジ ベースは、登録されたナレッジ ソースを横断して検索する**。Azure のリソースとしては、Azure AI Search に該当する（[MS Learn：Foundry IQ とは › コンポーネント](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/what-is-foundry-iq#components)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 26, "rankSpacing": 90, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  A["<div style='text-align:center;white-space:nowrap;min-width:110px;line-height:1.55;padding:4px 8px'><b>エージェント</b></div>"]
  subgraph IQ["<div style='width:624px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ</b></div>"]
    KB["<div style='text-align:center;white-space:nowrap;min-width:140px;line-height:1.55;padding:4px 8px'><b>ナレッジ ベース</b><br>横断して検索</div>"]
    K1["<div style='text-align:left;white-space:nowrap;min-width:210px;line-height:1.55;padding:4px 8px'><b>ナレッジ ソース</b><br>社内の規程（ファイル）</div>"]
    K2["<div style='text-align:left;white-space:nowrap;min-width:210px;line-height:1.55;padding:4px 8px'><b>ナレッジ ソース</b><br>製品の資料（SharePoint）</div>"]
    K3["<div style='text-align:left;white-space:nowrap;min-width:210px;line-height:1.55;padding:4px 8px'><b>ナレッジ ソース</b><br>公開の情報（Web）</div>"]
  end
  A -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>質問</div>" --> KB
  KB --> K1
  KB --> K2
  KB --> K3
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  class A box
  class KB conn
  class K1,K2,K3 box
  style IQ fill:#f0f5ee,stroke:#2e7d32
  linkStyle 0,1,2,3 stroke:#343a40
```

- **ナレッジ ソース**：検索の対象となるデータを指定する設定である。内容を事前に取り込む種類（ファイル、Azure Blob Storage、SharePoint など）と、検索のたびに取得する種類（Web、MCP サーバーなど）がある（[MS Learn：ナレッジ ソースとは › サポートされているナレッジ ソース](https://learn.microsoft.com/ja-jp/azure/search/agentic-knowledge-source-overview#supported-knowledge-sources)）
- **ナレッジ ベース**：1 つ以上のナレッジ ソースをまとめた、エージェントの呼び出し先である。検索の結果は、ナレッジ ソースの種類を問わず、同じ基準で関連度を評価し、1 つに統合する
- **チャット モデル**：ナレッジ ベースにチャット モデルを設定すると、質問の分解と、検索するナレッジ ソースの選択を、モデルが実行する。設定しない場合は、すべてのナレッジ ソースを検索する

> [!NOTE]
> **解説：Foundry IQ（Azure AI Search）の価格レベル**
>
> 価格レベルは、リソースの作成時に選択する。使用量に応じて課金されるサーバーレスと、確保した容量に対して課金される Basic、Standard がある。サーバーレスと、Basic、Standard の間は、作成後の変更が不可である。
>
> | 項目 | サーバーレス | Basic、Standard | Free |
> |---|---|---|---|
> | 課金 | ・処理の量（クエリ、インデックスの作成）<br>・インデックスのストレージの量<br>・処理がない時間は、ストレージのみ | 確保した容量（レプリカとパーティションの数）と時間 | 無料 |
> | 料金（Japan East） | ・処理：1 CU 時間あたり 0.29 ドル<br>・ストレージ：1 GB、1 か月あたり 0.29 ドル | 検索ユニット 1 つ、1 か月あたり<br>・Basic：約 99 ドル<br>・Standard（S1）：約 330 ドル | 0 ドル |
> | 容量の調整 | 自動 | レプリカとパーティションの数を指定 | 不可 |
> | ストレージの上限 | インデックスあたり 10 GB | ・Basic：パーティションあたり 15 GB<br>・Standard（S1）：パーティションあたり 160 GB | 50 MB |
> | <span style='white-space:nowrap'>受信方向のプライベート エンドポイント</span> | ◯ | ◯ | × |
> | 送信方向の共有プライベート リンク | × | ◯（条件あり） | × |
> | 適する用途 | 利用の頻度が低い、または利用量の変動が大きいワークロード | 利用量が安定した、運用環境のワークロード | <span style='white-space:nowrap'>チュートリアル、小規模な開発</span> |
>
> サーバーレスは、提供されるリージョンが限られる（[MS Learn：Foundry IQ で価格モデルとサービス レベルを選択する (Azure AI Search) › サーバーレス価格モデル](https://learn.microsoft.com/ja-jp/azure/search/search-sku-tier#serverless-pricing-model)）。
>
> 料金は、2026 年 12 月時点の値であり、リージョンによって異なる（[Azure：Foundry IQ の価格](https://azure.microsoft.com/ja-jp/pricing/details/search/)）。CU（コンピューティング ユニット）は、クエリやインデックスの作成が消費した CPU、メモリ、ディスクの量を換算した単位である（[MS Learn：Foundry IQ (Azure AI Search) サーバーレス サービスのコストを最適化する › サーバーレス モデルでのコストの決定方法](https://learn.microsoft.com/ja-jp/azure/search/serverless-cost-optimization#how-cost-is-determined-in-the-serverless-model)）。検索ユニットの数は、レプリカの数とパーティションの数の積である。

### 接続(Connection) と認証

**接続(Connection) は、呼び出し先のエンドポイントと、認証の種類を保持する設定である。認証の種類によって、トークンを取得するセキュリティ プリンシパルが決まる**。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 1, "nodeSpacing": 2, "rankSpacing": 64, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  T["<div style='text-align:center;white-space:nowrap;min-width:160px;line-height:1.55;padding:15px 30px'><b>エージェントのツール</b></div>"]
  subgraph CG[" "]
    C["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:15px 30px'><b>接続(Connection)</b><br>・エンドポイント<br>・認証の種類</div>"]
    P["<div style='display:flex;flex-direction:column;align-items:center'><div style='width:0;height:0;border-left:4px solid transparent;border-right:4px solid transparent;border-bottom:8px solid rgb(52,58,64)'></div><div style='width:1px;height:14px;background:rgb(52,58,64)'></div><div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>トークンの取得</div><div style='width:1px;height:14px;background:rgb(52,58,64)'></div><div style='width:0;height:0;border-left:4px solid transparent;border-right:4px solid transparent;border-top:8px solid rgb(52,58,64)'></div><div style='text-align:left;white-space:nowrap;background:rgb(243,240,255);border:1px solid rgb(112,72,232);padding:12px 26px 18px 26px'><div style='padding:0 2px 2px 2px'><b>セキュリティ プリンシパル</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(112,72,232);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:260px;'><b>サービス プリンシパル</b><br>プロジェクトのマネージド ID など</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(112,72,232);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:260px;'><b>ユーザー プリンシパル</b><br>エージェントを呼び出したユーザー</div></div></div>"]
  end
  S["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:15px 30px'><b>呼び出し先のリソース</b><br>ロールと権限を確認</div>"]
  T -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>参照</div>" --> C
  C -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>トークンで認証</div>" --> S
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class T,S box
  class C pr
  class P none
  style CG fill:none,stroke:none
  linkStyle 0,1 stroke:#343a40
```

- **サービス プリンシパル**（プロジェクトのマネージド ID など）：すべての利用者が、同じ権限で呼び出し先を利用する。呼び出し先のリソースで、サービス プリンシパルにロールを割り当てる
- **ユーザー プリンシパル**（エージェントを呼び出したユーザー）：利用者ごとに、本人の権限で呼び出し先を利用する（[MS Learn：モデル コンテキスト プロトコル (MCP) ツールの認証を設定する › 認証方法を選択する](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/mcp-authentication#choose-an-authentication-method)）

## 5.2 設計

### ナレッジと認証の構成

**社内の規則と MS Learn を、種類の異なるナレッジ ソースとして登録し、1 つのナレッジ ベースで横断して検索する**。PC の購入に関する質問への回答には、社内の規則（上限額、承認）と、製品の情報（Windows 11 の要件）の両方が必要である。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 70, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph PJ["<div style='width:270px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b>　<span style='font-size:13px;color:rgb(73,80,87)'>proj-fdyagenthandson</span></div>"]
    PA["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>Prompt Agent</b><br><span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-prompt</span></div>"]
  end
  subgraph IQ["<div style='width:887px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b>　<span style='font-size:13px;color:rgb(73,80,87)'>srch-fdyagenthandson</span></div>"]
    KB["<div style='text-align:left;white-space:nowrap;min-width:190px;line-height:1.55;padding:4px 8px'><b>ナレッジ ベース</b><br><span style='font-size:13px;color:rgb(73,80,87)'>kb-helpdesk</span><br>チャット モデル：gpt-5.4-mini</div>"]
    KS["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>ナレッジ ソース</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:300px;'><span style='font-size:13px;color:rgb(73,80,87)'>ks-guideline</span><br><b>ファイル</b>：PC 購入ガイドライン（PDF）</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:300px;'><span style='font-size:13px;color:rgb(73,80,87)'>ks-mslearn</span><br><b>MCP サーバー</b>：MS Learn</div></div>"]
  end
  PA -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 10px;background:rgb(243,240,255);border:1px solid rgb(112,72,232)'><b>接続(Connection)</b><br>認証：プロジェクトのマネージド ID</div>" --> KB
  KB -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>横断して検索</div>" --> KS
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  class PA box
  class KB,KS yel
  style PJ fill:#ffffff,stroke:#5b9bd5
  style IQ fill:#f0f5ee,stroke:#2e7d32
  linkStyle 0,1 stroke:#343a40
```

- **PC 購入ガイドライン（`pc-guideline.pdf`）**：買い替えの条件、PC の区分と上限額、承認、申請の期限を記載した、社内の規則である。例：1 台の金額が 200,000 円を超える場合は、部長の承認が必要である
- **MS Learn**：Microsoft の製品の技術文書である。Microsoft Learn MCP Server の検索のツールを、ナレッジ ソースとして登録する。MCP サーバーのナレッジ ソースは、プレビューである（[MS Learn：ナレッジ ソースとは › リモート知識ソース](https://learn.microsoft.com/ja-jp/azure/search/agentic-knowledge-source-overview#remote-knowledge-sources)）

| 設定 | 値 | 理由 |
|---|---|---|
| <span style='white-space:nowrap'>Foundry IQ の価格レベル</span> | サーバーレス | 使用したストレージと処理の量に応じた課金であり、短期間の利用に適する |
| 認証 | <span style='white-space:nowrap'>プロジェクトのマネージド ID</span> | API キーを利用しない。資格情報の保存と更新が不要である |
| ナレッジ ソースの種類 | ファイル、MCP サーバー | 社内の文書は、内容を事前に取り込む。MS Learn は、更新される公開の情報のため、検索のたびに取得する |
| チャット モデル | `gpt-5.4-mini` | 質問の内容に応じて、検索するナレッジ ソースを選択する。ナレッジ ベースが対応するモデルから選択する（[MS Learn：ナレッジ ベースを作成する › サポートされているモデル](https://learn.microsoft.com/ja-jp/azure/search/agentic-retrieval-how-to-create-knowledge-base#supported-models)） |
| 取得の推論作業 | 低 | MCP サーバーのナレッジ ソースは、「最小」に対応しない（[MS Learn：MCP サーバーのナレッジ ソースを作成する › 制限事項と考慮事項](https://learn.microsoft.com/ja-jp/azure/search/agentic-knowledge-source-how-to-mcp-server#limitations-and-considerations)） |
| 埋め込みモデル | `text-embedding-3-small` | 語句の一致に加えて、意味の近さで、PDF の該当箇所を検索する |

### ロールの割り当て

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 40, "rankSpacing": 150, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph WIQ[" "]
  subgraph IQ["<div style='width:480px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b>　<span style='font-size:13px;color:rgb(73,80,87)'>srch-fdyagenthandson</span></div>"]
    R2["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>検索インデックス データ閲覧者</b><br>ナレッジ ベースの検索</div>"]
  end
  end
  subgraph WFR[" "]
  subgraph FR["<div style='width:480px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b>　<span style='font-size:13px;color:rgb(73,80,87)'>foundry-fdyagenthandson</span></div>"]
    R1["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>Foundry User</b><br>エージェントの作成と実行</div>"]
    R3["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>Cognitive Services ユーザー</b><br>ナレッジ ベースのモデルの呼び出し</div>"]
  end
  end
  U["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>開発者</b><br>ユーザー プリンシパル</div>"]
  SI["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>Foundry IQ のマネージド ID</b><br><span style='font-size:13px;color:rgb(73,80,87)'>srch-fdyagenthandson</span><br>サービス プリンシパル</div>"]
  MI["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>プロジェクトのマネージド ID</b><br><span style='font-size:13px;color:rgb(73,80,87)'>proj-fdyagenthandson</span><br>サービス プリンシパル</div>"]
  U <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><span style='display:inline-block;min-width:22px;height:22px;line-height:22px;border-radius:11px;background:rgb(52,58,64);color:white;text-align:center;font-weight:bold;margin-right:8px'>1</span>割り当て</div>" --> R1
  SI <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><span style='display:inline-block;min-width:22px;height:22px;line-height:22px;border-radius:11px;background:rgb(52,58,64);color:white;text-align:center;font-weight:bold;margin-right:8px'>2</span>割り当て</div>" --> R3
  MI <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><span style='display:inline-block;min-width:22px;height:22px;line-height:22px;border-radius:11px;background:rgb(52,58,64);color:white;text-align:center;font-weight:bold;margin-right:8px'>3</span>割り当て</div>" --> R2
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  style WIQ fill:none,stroke:none
  class R2 box
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style WFR fill:none,stroke:none
  class R1,R3 box
  style FR fill:#eef1f8,stroke:#0078d4
  class U pr
  class MI,SI pr
  linkStyle 0 stroke:#343a40,marker-end:none
  linkStyle 1 stroke:#343a40,marker-end:none
  linkStyle 2 stroke:#343a40,marker-end:none
```

| # | スコープ<br><span style='white-space:nowrap'>（アクセス制御 (IAM) を設定するリソース）</span> | ロール | セキュリティ プリンシパル<br>（割り当て先） | 用途 |
|---|---|---|---|---|
| 1 | Foundry リソース<br>`foundry-fdyagenthandson` | Foundry User | 開発者<br>（ユーザー プリンシパル） | エージェントの作成と実行（割り当て済み） |
| 2 | Foundry リソース<br>`foundry-fdyagenthandson` | <span style='white-space:nowrap'>Cognitive Services ユーザー</span> | <span style='white-space:nowrap'>Foundry IQ `srch-fdyagenthandson`</span><br><span style='white-space:nowrap'>のマネージド ID（サービス プリンシパル）</span> | ナレッジ ベースによる、チャット モデルと埋め込みモデルの呼び出し（[MS Learn：ナレッジ ベースを作成する › アクセスの構成](https://learn.microsoft.com/ja-jp/azure/search/agentic-retrieval-how-to-create-knowledge-base#configure-access)） |
| 3 | Foundry IQ<br>`srch-fdyagenthandson` | <span style='white-space:nowrap'>検索インデックス データ閲覧者</span> | <span style='white-space:nowrap'>プロジェクト `proj-fdyagenthandson`</span><br><span style='white-space:nowrap'>のマネージド ID（サービス プリンシパル）</span> | エージェントによる、ナレッジ ベースの検索（[MS Learn：Foundry IQ (Azure AI Search) ナレッジ ベースを Foundry Agent Service に接続する › 認証とアクセス許可](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/foundry-iq-connect#authentication-and-permissions)） |

## 5.3 ハンズオン

- Foundry IQ のリソースを作成する
- マネージド ID を有効にする
- 検索インデックス データ閲覧者を割り当てる
- ナレッジ ベースを作成する
  - Foundry ポータルのプロジェクトを、Foundry IQ のリソースに接続する
  - ナレッジ ソースに、PC 購入ガイドライン（PDF）を追加する
  - ナレッジ ソースに、MS Learn（MCP サーバー）を追加する
- エージェントに追加する
- (テスト) ナレッジ ベースを検索する

### Foundry IQ のリソースを作成する

1. Azure ポータルの上部の検索ボックスに「Foundry IQ」と入力し、［Foundry IQ (Azure AI Search)］を選択して、［作成］を選択する

![05-01](images/ch5-01-search-foundry-iq-marked.png)
*Azure ポータルの［ホーム］の画面。検索ボックスで、Foundry IQ を検索した状態*

2. 次の値を入力する

| 項目 | 値 |
|---|---|
| サブスクリプション | 利用するサブスクリプション |
| リソース グループ | `rg-fdyagenthandson` |
| サービス名 | `srch-fdyagenthandson`（世界で一意の名前にする。使用済みの場合は、末尾に任意の文字を追加する） |
| 場所 | Japan East |
| 価格レベル | サーバーレス |

価格レベルの既定は Standard（1 か月あたり約 330 ドル）である。［価格レベルの変更］を選択し、［サーバーレス］の行を選択して、行が灰色になったことを確認した後、［Select］を選択する。1 回目の選択で灰色にならない場合は、再度選択する。

![05-02](images/ch5-03-pricing-tier-marked.png)
*［価格レベルの選択］の画面。サーバーレスの行を選択した状態*

3. ［価格レベル］の表示が［サーバーレス］であることを確認し、［確認して作成］>［作成］を選択する。1 分程度で完了する

![05-03](images/ch5-02-create-foundry-iq-marked.png)
*［検索サービスを作成する］の画面。名前、場所、価格レベルを設定した状態*

確認：Foundry IQ `srch-fdyagenthandson` の［概要］の画面が表示される。

### マネージド ID を有効にする

Foundry IQ が、Foundry リソースのモデルを呼び出すための ID を作成する。

1. Foundry IQ `srch-fdyagenthandson` の左のメニューで、［セキュリティとネットワーク］>［ID］を選択する
2. ［システム割り当て］の［状態］を［オン］に変更し、［保存］>［はい］を選択する

![05-04](images/ch5-08-managed-identity-marked.png)
*Foundry IQ srch-fdyagenthandson の［ID］の画面。システム割り当てマネージド ID をオンにし、保存する前の状態*

確認：保存の完了後、［状態］が［オン］のまま表示される。

### 検索インデックス データ閲覧者を割り当てる

プロジェクトのマネージド ID に、Foundry IQ の「検索インデックス データ閲覧者」を割り当てる。

1. Foundry IQ `srch-fdyagenthandson` の［アクセス制御 (IAM)］で、［追加］>［ロールの割り当ての追加］を選択する
2. 「検索インデックス」で検索し、［検索インデックス データ閲覧者］を選択して、［次へ］を選択する

![05-05](images/ch5-04-search-role-marked.png)
*［ロールの割り当ての追加］の［ロール］の画面。検索インデックス データ閲覧者を選択した状態*

3. ［マネージド ID］を選択し、［メンバーを選択する］を選択する
4. ［マネージド ID］の種類に［Foundry プロジェクト］を選択し、「fdyagenthandson」で絞り込む。プロジェクト（`proj-fdyagenthandson`）を選択し、［選択］を選択する

![05-06](images/ch5-05-search-role-members-marked.png)
*［マネージド ID の選択］の画面。プロジェクトのマネージド ID を選択した状態*

5. ［レビューと割り当て］を 2 回選択する

確認：［アクセス制御 (IAM)］の［ロールの割り当て］に、プロジェクトと［検索インデックス データ閲覧者］が表示される。

### ナレッジ ベースを作成する

1. Foundry ポータルでプロジェクトを開き、左のメニューの［ナレッジ］を選択する。［Foundry IQ リソース］に `srch-fdyagenthandson`、［認証の種類］に［プロジェクト マネージド ID］を選択し、［接続する］を選択する。プロジェクトに、Foundry IQ の接続(Connection) が作成済みの場合は、この操作は不要である

![05-07](images/ch5-06-connect-foundry-iq-marked.png)
*Foundry ポータルの［ナレッジ］の画面。Foundry IQ のリソースと認証の種類を選択した状態*

2. ［ナレッジ ベースの作成］を選択する

![05-08](images/ch5-07-create-knowledge-base-marked.png)
*Foundry ポータルの［ナレッジ］の画面。Foundry IQ の接続(Connection) の作成が完了した状態*

3. ［取得品質の向上］を展開し、次の値を入力する。チャット モデルを選択すると、Foundry IQ のマネージド ID にロールがないことを示すメッセージが表示されるため、［アクセスの許可］を選択する。Foundry リソースの「Cognitive Services ユーザー」が割り当てられる

| 項目 | 値 |
|---|---|
| 名前 | `kb-helpdesk` |
| 説明 | 社内の PC 購入ガイドラインと、MS Learn |
| チャット入力候補モデル | `gpt-5.4-mini` |
| 取得の推論作業 | 低 |

![05-09](images/ch5-09-knowledge-base-form-marked.png)
*［新しいナレッジ ベースの作成］の画面。チャット モデルを選択し、アクセスを許可する前の状態*

4. 画面の下の［ナレッジ ソース］で、［ソースの追加］>［さらに参照］を選択する

![05-10](images/ch5-10-add-source-marked.png)
*［新しいナレッジ ベースの作成］の画面。ソースの追加のメニューを開いた状態*

5. ［ファイル］を選択し、［接続］を選択する

![05-11](images/ch5-11-knowledge-type-marked.png)
*［ナレッジの種類を選択する］の画面。ファイルを選択した状態*

6. ［ファイルの追加］で、教材の `src/05-foundry-iq/pc-guideline.pdf` を選択する。次の値を入力し、［作成］を選択する。ファイルの取り込みは、1 分以内に完了する

| 項目 | 値 |
|---|---|
| 名前 | `ks-guideline` |
| 説明 | 社内の PC 購入ガイドライン。買い替えの条件、PC の区分と上限額、承認、申請の期限 |
| 埋め込みモデル | `text-embedding-3-small`（既定で選択済み） |

![05-12](images/ch5-12-file-source-marked.png)
*［ナレッジ ソースの作成］の画面。ファイル、名前、説明を設定した状態*

説明は、チャット モデルが、検索するナレッジ ソースを選択する際の、判断の材料になる。

7. ［ソースの追加］>［さらに参照］で［MCP サーバー］を選択し、［接続］を選択する。次の値を入力し、［作成］を選択する

| 項目 | 値 |
|---|---|
| 名前 | `ks-mslearn` |
| 説明 | MS Learn。Windows などの Microsoft の製品の、仕様と要件 |
| サーバー URL | `https://learn.microsoft.com/api/mcp` |
| 認証 | なし |
| ツール | ［ツールの追加］を選択し、`microsoft_docs_search` を入力 |

![05-13](images/ch5-13-mcp-source-marked.png)
*［ナレッジ ソースの作成］の画面。Microsoft Learn MCP Server の URL とツールを設定した状態*

8. 2 つのナレッジ ソースの［状態］が［アクティブ］であることを確認し、右上の［ナレッジ ベースの保存］を選択する

![05-14](images/ch5-14-save-knowledge-base-marked.png)
*［新しいナレッジ ベースの作成］の画面。2 つのナレッジ ソースを追加した状態*

確認：ナレッジ ベース `kb-helpdesk` の画面が表示される。

### エージェントに追加する

1. ナレッジ ベース `kb-helpdesk` の画面の右上の［エージェントで使用する］>［helpdesk-prompt］を選択する

![05-15](images/ch5-15-use-in-agent-marked.png)
*ナレッジ ベース kb-helpdesk の画面。エージェントで使用するのメニューを開いた状態*

Prompt Agent `helpdesk-prompt` のプレイグラウンドが開き、［ナレッジ］に、ナレッジ ベース `kb-helpdesk` が表示される。エージェントの新しいバージョンと、ナレッジ ベースの接続(Connection) が自動的に作成される。

2. ［ツール］の［MicrosoftLearnMCPserver］の［⋮］>［削除］を選択し、右上の［保存］を選択する。MS Learn の検索は、ナレッジ ベースを経由して実行するため、直接追加したツールは不要である

![05-16](images/ch5-16-remove-mcp-tool-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。MicrosoftLearnMCPserver のメニューを開いた状態*

確認：［ツール］に［コード インタープリター］、［ナレッジ］に［kb-helpdesk］が表示される。

### (テスト) ナレッジ ベースを検索する

1. チャットで、次の質問を送信する。前半は、ナレッジの追加の前に、回答が不可であった質問である

```text
1 台 350,000 円の開発用の PC を購入する場合の、必要な承認と、申請の期限を教えてください。あわせて、Windows 11 の最小要件のメモリとストレージを教えてください。
```

![05-17](images/ch5-17-agent-answer-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。社内の規則と MS Learn にもとづく回答と、出典が表示された状態*

確認：回答の内容が、次の表と一致する。

| 項目 | 回答 | 根拠 |
|---|---|---|
| 必要な承認 | 部長の承認（200,000 円を超えるため） | `pc-guideline.pdf` |
| 申請の期限 | 納品を希望する日の 10 営業日前 | `pc-guideline.pdf` |
| Windows 11 の最小要件 | メモリは 4 GB 以上、ストレージは 64 GB 以上 | MS Learn |

2. 回答の下の［トレース］を選択し、［ツールの実行］を選択する

![05-18](images/ch5-18-search-trace-marked.png)
*トレースの詳細の画面。ナレッジ ベースの検索を選択し、検索の語句と結果が表示された状態*

確認：社内の規則と Windows 11 の要件について、それぞれ［ツールの実行］が記録されている。［入力］に検索の語句、［出力］に、PDF または MS Learn から取得した箇所が表示される。

# 6. Toolbox の作成

Code Interpreter とナレッジ ベースを、1 つの Toolbox にまとめる。Prompt Agent `helpdesk-prompt` のツールを Toolbox のみに変更し、同じ質問に回答することを確認する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#e03131,stroke-width:4px
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#e03131,stroke-width:3px
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

- [6.1 基礎知識](#61-基礎知識)
  - [Toolbox とは](#toolbox-とは)
  - [バージョンとエンドポイント](#バージョンとエンドポイント)
- [6.2 設計](#62-設計)
  - [Toolbox の構成](#toolbox-の構成)
- [6.3 ハンズオン](#63-ハンズオン)
  - [Toolbox を作成する](#toolbox-を作成する)
  - [エージェントのツールを Toolbox に変更する](#エージェントのツールを-toolbox-に変更する)
  - [(テスト) Toolbox のツールを呼び出す](#テスト-toolbox-のツールを呼び出す)

## 6.1 基礎知識

### Toolbox とは

**Toolbox は、複数のツールを、1 つの MCP のエンドポイントにまとめて公開する機能である**。エージェントは、ツールごとの URL や認証を個別に設定せず、Toolbox のみを呼び出す（[MS Learn：Foundry の Toolbox とは何ですか？ › Toolbox を使用する理由](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/toolbox-overview#why-use-a-toolbox)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 80, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  C["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>ツールの利用者</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:210px;'>Prompt Agent</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:210px;'>Hosted Agent</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:210px;'>そのほかの MCP クライアント</div></div>"]
  TB["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>Toolbox</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:270px;'><b>エンドポイント</b>：MCP の URL が 1 つ</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:270px;'><b>設定</b>：ツールごとの認証と承認</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:270px;'><b>バージョン</b>：ツールの構成の履歴</div></div>"]
  T["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>ツール</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:180px;'>Code Interpreter</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:180px;'>MCP サーバー</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:180px;'>ナレッジ ベース</div></div>"]
  C -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>MCP で呼び出し</div>" --> TB
  TB -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>呼び出し</div>" --> T
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  class C,T box
  class TB blue
  linkStyle 0,1 stroke:#343a40
```

- **再利用**：ツールの定義、認証、承認を 1 回設定し、複数のエージェントで共有する。MCP に対応するクライアントであれば、Foundry の外からも利用可能である
- **ツール検索**：ツールの数が多い場合に、質問に関連するツールだけをモデルに渡す機能である。ツールの説明に要するトークン数を削減する

### バージョンとエンドポイント

**ツールの構成を変更すると、新しいバージョンが作成される。呼び出されるバージョンは、エンドポイントの種類で決まる**。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 64, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph CL["<div style='width:394px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>クライアント</b>（エージェント など）</div>"]
    E2["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>エンドポイント：バージョンの指定なし</b><br>…/toolboxes/名前/mcp</div>"]
    E1["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>エンドポイント：バージョンの指定あり</b><br>…/toolboxes/名前/versions/1/mcp</div>"]
  end
  subgraph TB["<div style='width:324px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
    V2["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>バージョン 2</b>（既定）<br>ツール A、ツール B、ツール C</div>"]
    V1["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>バージョン 1</b><br>ツール A、ツール B</div>"]
  end
  E2 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>既定のバージョン</div>" --> V2
  E1 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>指定したバージョン</div>" --> V1
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class E1,E2,V1 box
  class V2 yel
  style CL fill:#f8f9fa,stroke:#868e96
  style TB fill:#e7f5ff,stroke:#1971c2
  linkStyle 0,1 stroke:#343a40
```

- **バージョンの指定なし**：既定のバージョンが呼び出される。既定のバージョンを切り替えると、エージェントの設定を変更せずに、利用するツールが切り替わる
- **バージョンの指定あり**：指定したバージョンが呼び出される。既定に設定する前の動作確認と、バージョンを固定した利用に用いる

## 6.2 設計

### Toolbox の構成

**Prompt Agent `helpdesk-prompt` に個別に追加したツールとナレッジ ベースを、Toolbox `helpdesk-tools` に移し、エージェントのツールを Toolbox のみに変更する**。この Toolbox は、コードで実装するエージェントからも利用する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 70, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  L1["<div style='text-align:left;white-space:nowrap;min-width:90px'><b>変更前</b></div>"]
  L2["<div style='text-align:left;white-space:nowrap;min-width:90px'><b>変更後</b></div>"]
  P1["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>Prompt Agent</b><br><span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-prompt</span></div>"]
  P2["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>Prompt Agent</b><br><span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-prompt</span></div>"]
  T1["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェントに個別に追加したツール</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,249,219);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'><b>Code Interpreter</b>（pc-inventory.csv）</div><div style='text-align:left;white-space:nowrap;background:rgb(255,249,219);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'><b>ナレッジ ベース</b>（kb-helpdesk）</div></div>"]
  TB["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>Toolbox</b>　<span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-tools</span></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'><b>Code Interpreter</b>（pc-inventory.csv）</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'><b>ナレッジ ベース</b>（kb-helpdesk）</div></div>"]
  L1 ~~~ P1
  L2 ~~~ P2
  P1 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>ツールごとに追加</div>" --> T1
  P2 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>Toolbox のみを追加</div>" --> TB
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class L1,L2 none
  class P1,P2,T1 box
  class TB yel
  linkStyle 2,3 stroke:#343a40
```

| 設定 | 値 | 理由 |
|---|---|---|
| ツール | Code Interpreter、ナレッジ ベース | エージェントに個別に追加した 2 つを、同じ構成で移す |
| 既定のツール | `web_search` と `FoundryMCPServerpreview` を削除 | 利用しないツールを、モデルに渡さない |
| Code Interpreter の説明 | 処理の内容と、添付するデータを記載 | 説明は、モデルがツールを選択する際の、判断の材料になる |
| ツール検索 | オフ | ツールは 2 件と少なく、すべてのツールの説明をモデルに渡す |
| 承認 | 自動承認（既定） | 参照のみのツールである |

## 6.3 ハンズオン

- Toolbox を作成する
  - 既定のツールのうち、Web 検索と Foundry MCP Server を削除する
  - Code Interpreter に、PC の台帳（CSV）を添付する
  - ナレッジ ベースを追加する
- エージェントのツールを Toolbox に変更する
- (テスト) Toolbox のツールを呼び出す

### Toolbox を作成する

1. 左のメニューで［ツール］を選択し、［ツールボックスの作成］を選択する

![06-01](images/ch6-01-create-toolbox-marked.png)
*Foundry ポータルの［ツール］の画面。ツールボックスを作成する前の状態*

2. 次の値を入力する

| 項目 | 値 |
|---|---|
| 名前 | `helpdesk-tools` |
| 説明 | IT ヘルプデスクで共有するツール |

3. 既定で追加されている `web_search` と `FoundryMCPServerpreview` を、それぞれ［⋮］>［削除］で削除する

![06-02](images/ch6-02-remove-default-tools-marked.png)
*［ツールボックスの作成］の画面。web_search のメニューを開いた状態*

4. `code_interpreter` の［⋮］>［構成］を選択する。次の説明を入力し、［ファイルの参照］で `src/03-tools/pc-inventory.csv` を選択する。［状態］が［成功］になった後、［アタッチ］を選択する

```text
Python で集計とグラフの作成を実行する。pc-inventory.csv（PC の台帳。部署、区分、購入日、金額）を含む
```

![06-03](images/ch6-03-code-interpreter-config-marked.png)
*code_interpreter の構成の画面。説明を入力し、pc-inventory.csv のアップロードが完了した状態*

説明は、モデルがツールを選択するときの判断の材料になる。どの処理に利用するツールか、どのデータを含むかを記載する。

5. ［ツール検索］をオフにし、［追加］>［ツールの追加］を選択する。ツールは 2 件と少なく、すべてのツールの説明をモデルに渡すため、ツール検索は不要である

![06-04](images/ch6-04-add-tool-menu-marked.png)
*［ツールボックスの作成］の画面。ツールの追加のメニューを開いた状態*

6. ［構成済み］のタブで、ナレッジ ベースの接続(Connection)（`kb-kb-helpdesk-` で始まる名前）を選択し、［ツールを追加］を選択する。ナレッジ ベースは、既定で自動承認に設定される

![06-05](images/ch6-05-configured-tools-marked.png)
*［ツールの選択］の［構成済み］の画面。ナレッジ ベースの接続(Connection) を選択した状態*

7. 2 件のツールが表示されていることを確認し、右上の［作成］を選択する

![06-06](images/ch6-06-toolbox-tools-marked.png)
*［ツールボックスの作成］の画面。2 件のツールを追加した状態*

確認：Toolbox `helpdesk-tools` の画面に、バージョン（v1）、エンドポイント、コードの例が表示される。

![06-07](images/ch6-07-toolbox-created-marked.png)
*Toolbox helpdesk-tools の画面。エンドポイントと、Microsoft Agent Framework から利用するコードの例が表示された状態*

### エージェントのツールを Toolbox に変更する

1. 左のメニューの［エージェント］で Prompt Agent `helpdesk-prompt` を開き、［ツール］の［追加］>［ツールボックスを参照する］を選択する

![06-08](images/ch6-08-browse-toolbox-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。ツールの追加のメニューを開いた状態*

2. Toolbox の［helpdesk-tools］を選択し、［アタッチ］を選択する

![06-09](images/ch6-09-select-toolbox-marked.png)
*［ツールボックスの選択］の画面。Toolbox helpdesk-tools を選択した状態*

3. 個別に追加したツールとナレッジ ベースが外れ、［ツール］に Toolbox `helpdesk-tools` だけが表示されていることを確認し、［保存］を選択する

![06-10](images/ch6-10-toolbox-attached-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。Toolbox をアタッチし、保存する前の状態*

> [!NOTE]
> **解説：ポータルでアタッチした Toolbox のバージョン**
>
> ポータルでアタッチした Toolbox は、その時点のバージョン（v1）に固定される。Toolbox を変更した場合は、エージェントの画面で、利用するバージョンを更新する。

### (テスト) Toolbox のツールを呼び出す

次の 3 つの質問を、チャットで順に送信する。3 つ目の質問は、社内の規則の検索と、台帳の集計の両方が必要である。

```text
1 台 350,000 円の開発用の PC を購入する場合の、必要な承認と、申請の期限を教えてください。
```

```text
pc-inventory.csv を集計し、2026 年 12 月 1 日の時点で、購入から 4 年以上が経過した PC の台数を、部署ごとの表にしてください。
```

```text
営業部の PC のうち、2026 年 12 月 1 日の時点で買い替えの対象になる PC の資産番号と、買い替える場合の 1 台の上限額を教えてください。
```

![06-11](images/ch6-11-toolbox-answer-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。Toolbox のナレッジ ベースと Code Interpreter を利用した回答が表示された状態*

確認：次の内容の回答が、承認の確認なしに表示される。回答の下には、利用したツールとして Toolbox `helpdesk-tools` が表示される。

| 質問 | Toolbox の中で利用されるツール | 回答 |
|---|---|---|
| PC の購入に必要な承認と期限 | ナレッジ ベース | 部長の承認、納品を希望する日の 10 営業日前 |
| 4 年以上が経過した PC の台数 | Code Interpreter | 開発部 4 台、営業部 3 台、人事部 1 台 |
| 営業部の買い替えの対象と上限額 | ナレッジ ベース、Code Interpreter | `PC-009`、`PC-010`、`PC-011`、上限額は 200,000 円 |

# 7. Hosted Agent のデプロイ

Microsoft Agent Framework のコードで、IT ヘルプデスクのエージェント `helpdesk-hosted` を実装する。localhost で動作を確認した後、Foundry に Hosted Agent としてデプロイする。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:4px solid rgb(224,49,49);padding:4px 9px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:4px solid rgb(224,49,49);padding:4px 9px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#e03131,stroke-width:3px
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

- [7.1 基礎知識](#71-基礎知識)
  - [Microsoft Agent Framework とは](#microsoft-agent-framework-とは)
  - [チャット クライアント](#チャット-クライアント)
  - [Hosted Agent とは](#hosted-agent-とは)
  - [Hosted Agent の課金体系](#hosted-agent-の課金体系)
  - [Hosted Agent のデプロイの方法](#hosted-agent-のデプロイの方法)
- [7.2 設計](#72-設計)
  - [全体の構成](#全体の構成)
  - [デプロイの構成](#デプロイの構成)
  - [ファイルの構成](#ファイルの構成)
  - [Hosted Agent のコード](#hosted-agent-のコード)
  - [デプロイのコード](#デプロイのコード)
- [7.3 ハンズオン](#73-ハンズオン)
  - [.env を設定する](#env-を設定する)
  - [(テスト) localhost で Hosted Agent を実行する](#テスト-localhost-で-hosted-agent-を実行する)
  - [Foundry に Hosted Agent をデプロイする](#foundry-に-hosted-agent-をデプロイする)
  - [(テスト) Foundry の Hosted Agent を呼び出す](#テスト-foundry-の-hosted-agent-を呼び出す)

## 7.1 基礎知識

### Microsoft Agent Framework とは

Microsoft Agent Framework は、AI エージェントをコードで実装するための、オープンソースの開発キットである。Semantic Kernel と AutoGen の後継であり、Python と .NET に対応する（[MS Learn：Microsoft Agent Framework › Agent Framework の理由](https://learn.microsoft.com/ja-jp/agent-framework/overview/?pivots=programming-language-python#why-agent-framework)）。

エージェントは、チャット クライアント、指示プロンプト、ツールを組み合わせて定義し、サーバーとして起動する。次のコードは、天気を回答するエージェントの、最小の構成の例である。

```python
from typing import Annotated

from agent_framework import Agent, tool
from agent_framework.foundry import FoundryChatClient
from agent_framework_foundry_hosting import ResponsesHostServer
from azure.identity import DefaultAzureCredential

# ツール：関数に @tool を付ける。関数の名前、説明、引数の説明をもとに、モデルが呼び出しの要否を判断する
@tool
def get_weather(city: Annotated[str, "都市の名前"]) -> str:
    """指定した都市の天気を取得する。"""
    return f"{city}：晴れ、気温は 18 度"

# チャット クライアント：モデルの呼び出し先を指定する
client = FoundryChatClient(
    project_endpoint="https://<Foundry リソース名>.services.ai.azure.com/api/projects/<プロジェクト名>",
    model="<モデルのデプロイ名>",
    credential=DefaultAzureCredential(),  # API キーを利用せず、Microsoft Entra ID で認証する
)

# エージェント：チャット クライアント、指示プロンプト、ツールを組み合わせる
agent = Agent(
    client=client,
    instructions="あなたは、天気を案内するエージェントです。日本語で、1 文で回答する。",
    tools=[get_weather],
    default_options={"store": False},  # 会話の履歴は、サーバーが管理する
)

# サーバー：エージェントを起動し、Responses API の形式でリクエストを受け付ける（http://localhost:8088）
ResponsesHostServer(agent).run()
```

コードの各部分と、呼び出し元、モデル、Toolbox の関係は、次のとおりである。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 26, "rankSpacing": 64, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  C["<div style='text-align:center;white-space:nowrap;min-width:100px;line-height:1.55;padding:4px 8px'><b>呼び出し元</b></div>"]
  subgraph CD["<div style='width:860px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>エージェントのコード</b></div>"]
    SV["<div style='text-align:left;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>サーバー</b><br><span style='font-size:13px;color:rgb(73,80,87)'>ResponsesHostServer</span><br>リクエストの受け付け</div>"]
    subgraph WA[" "]
    subgraph AG["<div style='width:444px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>エージェント</b>　<span style='font-size:13px;color:rgb(73,80,87)'>Agent</span></div>"]
      I["<div style='text-align:left;white-space:nowrap;min-width:350px;line-height:1.55;padding:4px 8px'><b>指示プロンプト</b>：役割と回答の規則</div>"]
      M["<div style='text-align:left;white-space:nowrap;min-width:350px;line-height:1.55;padding:4px 8px'><b>チャット クライアント</b>：FoundryChatClient</div>"]
      T["<div style='text-align:left;white-space:nowrap;min-width:350px;line-height:1.55;padding:4px 8px'><b>ツール</b><br>・関数ツール：@tool を付けた関数<br>・Toolbox：FoundryToolbox</div>"]
    end
    end
  end
  MD["<div style='text-align:center;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>モデルのデプロイ</b></div>"]
  TB["<div style='text-align:center;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>Toolbox</b></div>"]
  C -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>Responses API</div>" --> SV
  SV ~~~ I
  SV --> M
  SV ~~~ T
  M -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>Responses API</div>" --> MD
  T -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>MCP</div>" --> TB
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class C,SV,MD,TB,I,M,T box
  style CD fill:#fff9db,stroke:#e0b400
  style WA fill:none,stroke:none
  style AG fill:#e7f5ff,stroke:#1971c2
  linkStyle 0,2,4,5 stroke:#343a40
```

- **サーバー**：`ResponsesHostServer` は、エージェントを Responses API の形式で公開する（[MS Learn：Foundry がホストするエージェント › 応答プロトコル](https://learn.microsoft.com/ja-jp/agent-framework/hosting/foundry-hosted-agent?pivots=programming-language-python#responses-protocol)）。同じコードが、localhost と Foundry の両方で動作する
- **サーバーを利用しない実行**：コードの中で 1 回のみ実行する場合は、サーバーを起動せず、`await agent.run("質問")` でエージェントを直接呼び出す

**<ツール>**

ツールは、次の 3 種類を、`tools` に並べて指定する（[MS Learn：ツールの追加 › ツールの種類](https://learn.microsoft.com/ja-jp/agent-framework/journey/adding-tools?pivots=programming-language-python#types-of-tools)）。

| 種類 | コードでの指定 | 実行される場所 |
|---|---|---|
| 関数ツール | `@tool` を付けた関数 | エージェントのコードの中 |
| MCP サーバーのツール | `FoundryToolbox`（Toolbox）、`MCPStreamableHTTPTool`（任意の MCP サーバー） | MCP サーバー |
| 組み込みツール | `client.get_code_interpreter_tool()`、`client.get_web_search_tool()` など | モデルを提供するサービス（Foundry など） |

### チャット クライアント

**チャット クライアントは、エージェントからモデルを呼び出すクラスである。Foundry のモデルの呼び出しには、`FoundryChatClient` または `OpenAIChatClient` を利用する。2 つのクラスは、想定するエンドポイントが異なる**（[MS Learn：Microsoft Foundry モデル提供元 › 適切な Python クライアントを選択する](https://learn.microsoft.com/ja-jp/agent-framework/integrations/by-component/model-providers/microsoft-foundry?pivots=programming-language-python#choose-the-right-python-client)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 34, "rankSpacing": 76, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph CD["<div style='width:276px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>エージェントのコード</b></div>"]
    FC["<div style='text-align:center;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>FoundryChatClient</b></div>"]
    OC["<div style='text-align:center;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>OpenAIChatClient</b></div>"]
  end
  subgraph FR["<div style='width:986px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
    E1["<div style='text-align:left;white-space:nowrap;min-width:280px;line-height:1.55;padding:4px 8px'><b>リソース単位のエンドポイント</b><br>…/openai/v1</div>"]
    subgraph PJ["<div style='width:834px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
      FT["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>Foundry 固有のツール</b><br>Azure AI Search、Grounding with Bing など</div>"]
      E2["<div style='text-align:left;white-space:nowrap;min-width:280px;line-height:1.55;padding:4px 8px'><b>プロジェクト エンドポイント</b><br>…/api/projects/名前/openai/v1</div>"]
    end
    MD["<div style='text-align:center;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>モデルのデプロイ</b></div>"]
    SA0@{ shape: anchor }
  end
  E1 --> MD
  OC --> E1
  E2 ~~~ SA0
  E2 ~~~ FT
  E2 --> FT
  E2 ~~~ FT
  E2 --> MD
  FC --> E2
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class FC,OC,E1,E2,FT box
  class MD fr
  style CD fill:#fff9db,stroke:#e0b400
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  classDef spt fill:none,stroke:none,opacity:0
  class SA0 spt
  linkStyle 7,1,4,6,0 stroke:#343a40
  linkStyle 6 interpolate basis
  linkStyle 4 interpolate linear
```

- **プロジェクト エンドポイント**：Foundry リソースの中に作成した、プロジェクトのエンドポイントである。モデルに加えて、Foundry 固有のツールと、プロジェクトのデータ（エージェント、Toolbox、ファイルなど）を利用可能である
- **リソース単位のエンドポイント**：Foundry リソースのエンドポイントである。モデルと、OpenAI と共通のツール（Code Interpreter、Web 検索など）を利用可能である

| 項目 | `FoundryChatClient` | `OpenAIChatClient` |
|---|---|---|
| 想定するエンドポイント | プロジェクト エンドポイント | リソース単位のエンドポイント |
| URL の指定 | `project_endpoint` に、`…/api/projects/名前` までを指定する。`/openai/v1` は、自動で追加される | `base_url` に、`…/openai/v1/` までを指定する |
| トークンの対象（audience） | `https://ai.azure.com` | `https://cognitiveservices.azure.com` |
| Foundry 固有のツールの指定 | ◯ | × |

**<共通の実装>**

2 つのクラスは、Responses API でモデルを呼び出す共通の実装 `RawOpenAIChatClient` を継承している。`FoundryChatClient` は、共通の実装に、プロジェクト エンドポイント向けの設定と、Foundry 固有のツールを指定するメソッドを追加したクラスである。次の図は、主な設定とメソッドを示す。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "class": {"nodeSpacing": 70, "rankSpacing": 60}}}%%
classDiagram
  direction BT
  class RawOpenAIChatClient["RawOpenAIChatClient（共通の実装）"] {
    モデルの呼び出し先と、認証の設定
    get_response() モデルの呼び出し（Responses API）
    get_code_interpreter_tool() Code Interpreter の指定
    get_web_search_tool() Web 検索の指定
    get_mcp_tool() MCP サーバーの指定
  }
  class FoundryChatClient {
    プロジェクト エンドポイント向けの設定
    get_azure_ai_search_tool() Azure AI Search の指定
    get_bing_grounding_tool() Grounding with Bing の指定
    get_sharepoint_tool() SharePoint の指定
  }
  class OpenAIChatClient {
    共通の実装を、そのまま利用
  }
  FoundryChatClient --|> RawOpenAIChatClient : 継承
  OpenAIChatClient --|> RawOpenAIChatClient : 継承
  style RawOpenAIChatClient fill:#e7f5ff,stroke:#1971c2
  style FoundryChatClient fill:#fff9db,stroke:#e0b400
  style OpenAIChatClient fill:#fff9db,stroke:#e0b400
```

- **共通の実装から継承する機能**：モデルの呼び出し（`get_response()`）と、OpenAI と共通のツール（Code Interpreter、Web 検索、MCP サーバーなど）を指定するメソッドである。エージェントの定義、関数ツール、Toolbox の指定の方法も、2 つのクラスで同じである
- **`FoundryChatClient` に追加されている機能**：プロジェクト エンドポイント向けの設定と、Foundry 固有のツール（Azure AI Search、Grounding with Bing、SharePoint など）を指定するメソッドである。プロジェクト エンドポイントを利用する場合は、`FoundryChatClient` を選択する

### Hosted Agent とは

**Hosted Agent は、コードで実装したエージェントを、Foundry が管理する実行環境で動作させる機能である**（[MS Learn：ホスト型エージェントとは › しくみ](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/hosted-agents#how-it-works)）。Microsoft Agent Framework のほか、LangChain、LangGraph、OpenAI Agents SDK、Claude Agent SDK などのフレームワークや、独自のコードに対応する（[MS Learn：Microsoft Foundry のエージェント › ホスト型エージェント](https://learn.microsoft.com/ja-jp/azure/foundry/agents/overview#hosted-agents)）。対応する言語は、Python と C# である。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 34, "rankSpacing": 60, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  DEV["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>開発者が用意</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:230px;'><b>コード</b><br>Microsoft Agent Framework<br>などで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:230px;'><b>構成</b><br>CPU、メモリ、環境変数 など</div></div>"]
  U["<div style='text-align:center;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>利用者、アプリケーション</b></div>"]
  subgraph FD["<div style='width:1081px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry が管理</b></div>"]
    subgraph WM[" "]
    subgraph MG["<div style='width:409px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry Agent Service</b></div>"]
      VR["<div style='text-align:left;white-space:nowrap;min-width:310px;line-height:1.55;padding:4px 8px'><b>バージョン</b><br>コードと構成を保存</div>"]
      EP["<div style='text-align:left;white-space:nowrap;min-width:310px;line-height:1.55;padding:4px 8px'><b>エンドポイント</b><br>次のプロトコルで、リクエストを受け付け<br>Responses、Activity Protocol、Invocations、<br>A2A、MCP</div>"]
    end
    end
    subgraph WR[" "]
    subgraph RT["<div style='width:398px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Micro VM の実行環境</b>（セッションごとに起動）</div>"]
      R1["<div style='text-align:left;white-space:nowrap;min-width:270px;line-height:1.55;padding:4px 8px'><b>エージェントのコード</b><br>バージョンの内容で起動</div>"]
      R2["<div style='text-align:left;white-space:nowrap;min-width:270px;line-height:1.55;padding:4px 8px'><b>リクエストの処理</b><br>エージェント ID で、モデルやツールを利用</div>"]
    end
    end
  end
  DEV -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>デプロイ</div>" --> VR
  U -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>リクエスト</div>" --> EP
  VR --> R1
  EP --> R2
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class DEV yel
  class U,R1,R2,VR,EP box
  style FD fill:#eef1f8,stroke:#0078d4
  style WM fill:none,stroke:none
  style WR fill:none,stroke:none
  style MG fill:#ffffff,stroke:#5b9bd5
  style RT fill:#e7f5ff,stroke:#1971c2
  linkStyle 0,1,2,3 stroke:#343a40
```

- **バージョン**：デプロイのたびに、コードと構成を保存した、新しいバージョンが作成される。以降のリクエストは、新しいバージョンで処理される
- **エンドポイント**：Hosted Agent ごとに、1 つ作成される。新しいバージョンをデプロイしても、URL は変わらない
- **実行環境**：軽量の仮想マシンである Micro VM で、エージェントのコードを実行する（[MS Learn：Foundry Agent Service ネットワークの詳細 › 主な概念](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/agents-networking-deep-dive#key-concepts)）。会話（セッション）ごとに起動し、ほかのセッションから分離される。リクエストがない状態が一定の時間（既定は 15 分）継続すると停止し、次のリクエストで再開する
- **エージェント ID**：Hosted Agent ごとに自動で作成される、サービス プリンシパルの一種である。コードは、この ID で、モデルやツールを利用する。同じプロジェクトのモデルは、既定で利用可能である。ほかのリソースを利用する場合は、エージェント ID にロールを割り当てる（[MS Learn：ホスト型エージェントとは › エージェント ID とエンドポイント](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/hosted-agents#agent-identity-and-endpoint)）

**<プロトコル>**

エンドポイントでは、次の 5 つのプロトコルを利用可能であり、1 つのエージェントで、複数のプロトコルを有効にすることも可能である（[MS Learn：エージェントを構成して共有する › プロトコル](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/configure-agent#protocols)）。会話形式のエージェントには、Responses が適する。

| プロトコル | 用途 | 呼び出し元 |
|---|---|---|
| Responses | OpenAI の Responses API と互換の会話 | OpenAI 互換の SDK を利用するアプリケーション |
| Activity Protocol | Microsoft 365 のチャネルとの会話 | Microsoft 365 Copilot、Teams など |
| Invocations | 任意の JSON の、リクエストと応答 | 独自のクライアント |
| A2A | エージェント間の委任（Hosted Agent では、プレビュー） | ほかのエージェント |
| MCP | MCP サーバーとしての公開（プレビュー） | MCP クライアント |

### Hosted Agent の課金体系

**Hosted Agent では、Prompt Agent と同じモデルとツールの料金に加えて、実行環境の料金が発生する。実行環境の料金は、セッションごとに、割り当てた CPU とメモリの量と、実行環境が起動している時間で決まる**（[MS Learn：ホスト型エージェントとは › 価格](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/hosted-agents#pricing)）。

| 課金の対象 | 料金の決まり方 | Prompt Agent との違い |
|---|---|---|
| **実行環境** | **セッションごとに、割り当てた CPU とメモリの量と、起動している時間** | **Hosted Agent のみで発生する** |
| モデル | 処理したトークンの量 | 同じ |
| ツール、ナレッジ | ツール、ナレッジごとの料金 | 同じ |

実行環境は、起動している間が、課金の対象である。リクエストの処理中に加えて、次のリクエストの待機中を含む。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 44, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph RUN["<div style='width:522px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>起動中</b>　<b style='color:rgb(201,42,42)'>課金の対象</b></div>"]
    A["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>処理中</b><br>リクエストを処理</div>"]
    W["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>待機中</b><br>次のリクエストを待機</div>"]
  end
  C["<div style='text-align:left;white-space:nowrap;min-width:215px;line-height:1.55;padding:4px 8px'><b>停止中</b>　<b style='color:rgb(73,80,87)'>課金なし</b><br>セッションの状態を保存し、<br>実行環境を解放</div>"]
  R["<div style='text-align:left;white-space:nowrap;min-width:215px;line-height:1.55;padding:4px 8px'><b>再開</b>　<b style='color:rgb(201,42,42)'>課金の対象</b><br>実行環境を起動し、<br>セッションの状態を復元</div>"]
  A <--> W
  W -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>リクエストがない状態が継続</b><br>アイドル タイムアウト：既定は 15 分</div>" --> C
  C -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>次のリクエスト</div>" --> R
  classDef box fill:#ffffff,stroke:#495057
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef blue fill:#eaf3fc,stroke:#8cb9e6
  class A,W box
  class C gray
  class R blue
  style RUN fill:#eaf3fc,stroke:#8cb9e6
  linkStyle 0,1,2 stroke:#343a40
```

- **セッションごとの課金**：実行環境は、セッションごとに起動する。料金は、同時に起動しているセッションの数に比例する
- **割り当てた量への課金**：料金は、バージョンの構成で指定した CPU とメモリの量をもとに計算される。コードが実際に使用した量には依存しない
- **待機中の課金**：リクエストがない状態が、アイドル タイムアウトの時間（既定は 15 分。2 分から 240 分の範囲で指定）継続すると、実行環境は停止する。停止までの待機中は、課金の対象である。停止中は、次のリクエストで再開するまで、課金されない

> [!NOTE]
> **解説：実行環境の料金の例**
>
> 単価は、CPU 1 コアあたり 1 時間 0.1094 ドル、メモリ 1 GiB あたり 1 時間 0.0130 ドルである。Japan East の、2026 年 12 月時点の値であり、リージョンによって異なる（[Azure：Foundry Agent Service の価格](https://azure.microsoft.com/ja-jp/pricing/details/foundry-agent-service/)）。
>
> | 条件 | 料金 |
> |---|---|
> | 0.5 コアと 1 GiB を割り当てた 1 つのセッションが、1 時間起動 | 0.5 × 0.1094 + 1 × 0.0130 = 約 0.068 ドル |
> | 同じ割り当ての 10 のセッションが、8 時間起動 | 0.068 × 10 × 8 = 約 5.4 ドル |
>
> 料金を抑えるには、CPU とメモリを、処理の負荷に合わせて指定し、アイドル タイムアウトを短縮する。アイドル タイムアウトを短縮すると、再開の回数が増加し、再開後の最初の応答が遅くなる。

### Hosted Agent のデプロイの方法

**Hosted Agent のデプロイでは、コードの形式と、デプロイの手段を選択する**（[MS Learn：ソース コードからホストされたエージェントをデプロイする › デプロイのライフサイクル](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/deploy-hosted-agent-code#deployment-lifecycle)）。どの組み合わせでも、デプロイのたびに、コードと構成を保存した新しいバージョンが作成される。バージョンの状態が `active` に変化すると、エンドポイントで呼び出し可能になる。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 26, "rankSpacing": 64, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  SRC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>コードの形式</b>　いずれかを選択</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'><b>ソース コード（ZIP）</b><br>パッケージは、Foundry が導入</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:250px;'><b>コンテナー イメージ</b><br>Azure Container Registry に登録</div></div>"]
  subgraph MS["<div style='width:344px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>デプロイの手段</b>　いずれかを選択</div>"]
    M2["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>VS Code の拡張機能</b><br>VS Code の画面から実行</div>"]
    M1["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>SDK、REST API</b><br>自身のコードから実行</div>"]
    M3["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>Azure Developer CLI</b><br>コマンド、または CI/CD で実行</div>"]
  end
  subgraph FD["<div style='width:507px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry に作成する対象</b></div>"]
    F1["<div style='text-align:left;white-space:nowrap;min-width:400px;line-height:1.55;padding:4px 8px'><b>Hosted Agent</b><br>作成済みのプロジェクトに、エージェントのみをデプロイ</div>"]
    F2["<div style='text-align:left;white-space:nowrap;min-width:400px;line-height:1.55;padding:4px 8px'><b>Hosted Agent</b><br>作成済みのプロジェクトに、エージェントのみをデプロイ</div>"]
    F3["<div style='text-align:left;white-space:nowrap;min-width:400px;line-height:1.55;padding:4px 8px'><b>プロジェクト、モデルのデプロイ、Hosted Agent</b><br>環境の全体を、1 つの構成ファイルから作成</div>"]
  end
  SRC ~~~ M1
  SRC --> MS
  SRC ~~~ M3
  M1 --> F1
  M2 --> F2
  M3 --> F3
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class SRC yel
  class M1,M2,M3,F1,F2,F3 box
  style MS fill:#f8f9fa,stroke:#868e96
  style FD fill:#eef1f8,stroke:#0078d4
  linkStyle 1,3,4,5 stroke:#343a40
```

**<コードの形式>**

| コードの形式 | 内容 | 適する場面 |
|---|---|---|
| <span style='white-space:nowrap'>ソース コード（ZIP）</span> | Python または .NET のコードを、ZIP にまとめて送信する。パッケージは、Foundry が導入する | コンテナー イメージの作成と、Azure Container Registry の準備を省略する |
| <span style='white-space:nowrap'>コンテナー イメージ</span> | コンテナー イメージを作成し、Azure Container Registry に登録する | 実行環境の内容を、自身で管理する。既存の Dockerfile を利用する |

**<デプロイの手段>**

**作成済みのプロジェクトに、エージェントのみをデプロイする場合は、SDK または VS Code の拡張機能を利用する。プロジェクトとモデルのデプロイも含める場合は、Azure Developer CLI を利用する**。

| 適する場面 | デプロイの手段 | 操作 |
|---|---|---|
| **デプロイを、コードやツールに組み込む**<br><span style='white-space:nowrap'>バージョンの作成と状態の確認を、スクリプトで自動化する</span> | <span style='white-space:nowrap'>SDK、REST API</span> | ZIP の作成、送信、状態の確認の処理を、コードに記載して実行する。Python では、`azure-ai-projects` を利用する（[MS Learn：Microsoft Foundry SDK とエンドポイント › Foundry SDK](https://learn.microsoft.com/ja-jp/azure/foundry/how-to/develop/sdk-overview#foundry-sdk)） |
| **開発中に、エディターからデプロイする**<br>コードの編集、localhost での実行、デプロイを、1 つの画面で実施する | <span style='white-space:nowrap'>VS Code の拡張機能</span> | Microsoft Foundry Toolkit for Visual Studio Code の画面で、プロジェクト、コードの形式、CPU とメモリなどを選択して実行する（[MS Learn：Microsoft Foundry Toolkit for Visual Studio Code を使用してホストされるエージェントを作成する › ホストされるエージェントをデプロイする](https://learn.microsoft.com/ja-jp/azure/foundry/how-to/develop/vs-code-agents-workflow-pro-code#deploy-the-hosted-agent)） |
| **環境の全体を構築する**<br>プロジェクト、モデルのデプロイ、エージェントを、開発、検証、本番の環境に、同じ構成で作成する | <span style='white-space:nowrap'>Azure Developer CLI（`azd`）</span> | 構成を `azure.yaml` に記載し、`azd up` を実行する（[MS Learn：ホストされるエージェントをデプロイする › 1 つのコマンドでデプロイする](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/deploy-hosted-agent#deploy-with-one-command)）。`azd pipeline config` を実行すると、CI/CD のパイプラインを作成する（[MS Learn：Azure Developer CLI を使用してホストされるエージェントの CI/CD を設定する › パイプラインを構成する](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/set-up-ci-cd-cli#configure-the-pipeline)） |

**<構成の指定>**

構成には、実行環境に割り当てる CPU とメモリ、コードに渡す環境変数などを指定する。

| 項目 | 指定する内容 |
|---|---|
| CPU、メモリ | 1 つのセッションに割り当てる量。0.25 コアと 0.5 GiB、0.5 コアと 1 GiB、1 コアと 2 GiB から、16 コアと 32 GiB までの、7 種類の組み合わせから選択する（[MS Learn：ホスト型エージェントとは › サンドボックスのサイズ](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/hosted-agents#sandbox-sizes)） |
| 環境変数 | モデルのデプロイ名などの、環境によって異なる値。プロジェクトのエンドポイント（`FOUNDRY_PROJECT_ENDPOINT`）は、Foundry が自動で設定する。パスワードなどの秘密の値は記載しない |
| プロトコル | コードが受け付けるプロトコルと、プロトコルのバージョン |
| <span style='white-space:nowrap'>ランタイム、起動のコマンド</span> | 言語のバージョン、起動のコマンド、パッケージの導入の方法（ソース コードの場合） |

構成は、バージョンごとに保存され、作成後の変更は不可である。CPU やメモリを変更する場合も、新しいバージョンをデプロイする。

次のコードは、Python SDK で構成を定義し、ソース コードをデプロイする例である。

```python
from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import CodeConfiguration, HostedAgentDefinition, ProtocolVersionRecord
from azure.identity import DefaultAzureCredential

# 構成：Hosted Agent の 1 つのバージョンの内容を定義する
definition = HostedAgentDefinition(
    cpu="0.5",  # 1 つのセッションに割り当てる CPU（コア）
    memory="1Gi",  # 1 つのセッションに割り当てるメモリ
    environment_variables={"MODEL_DEPLOYMENT_NAME": "<モデルのデプロイ名>"},  # コードに渡す環境変数
    protocol_versions=[ProtocolVersionRecord(protocol="responses", version="2.0.0")],  # 受け付けるプロトコル
    code_configuration=CodeConfiguration(
        runtime="python_3_13",  # 言語とバージョン
        entry_point=["python", "main.py"],  # 起動のコマンド
        dependency_resolution="remote_build",  # requirements.txt のパッケージを、Foundry で導入する
    ),
)

# デプロイ：コードの ZIP と構成を Foundry に送信し、新しいバージョンを作成する
project = AIProjectClient(
    endpoint="https://<Foundry リソース名>.services.ai.azure.com/api/projects/<プロジェクト名>",
    credential=DefaultAzureCredential(),
)
with open("agent.zip", "rb") as code:
    version = project.agents.create_version_from_code(
        agent_name="<エージェント名>", definition=definition, code=code
    )
print(version.version, version.status)
```

## 7.2 設計

### 全体の構成

**Prompt Agent `helpdesk-prompt` と同じ指示プロンプトと Toolbox に、自作の関数を 1 つ追加したエージェントを、Microsoft Agent Framework のコードで実装し、Hosted Agent としてデプロイする**。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 70, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  U["<div style='text-align:center;white-space:nowrap;min-width:180px;line-height:1.55;padding:4px 8px'><b>利用者、アプリケーション</b></div>"]
  subgraph PJ["<div style='width:728px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b>　<span style='font-size:13px;color:rgb(73,80,87)'>proj-fdyagenthandson</span></div>"]
    D["<div style='width:1px;height:1px'></div>"]
    HA["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>Hosted Agent</b>　<span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-hosted</span></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:300px;'><b>指示プロンプト</b>：helpdesk-prompt と共通</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:300px;'><b>自作の関数</b>：check_replacement<br>購入日から、買い替えの対象かを判定</div></div>"]
    TB["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>Toolbox</b><br><span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-tools</span></div>"]
  end
  MD["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>モデルのデプロイ</b><br><span style='font-size:13px;color:rgb(73,80,87)'>gpt-6.1-terra</span></div>"]
  HA ~~~ D
  U -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>Responses API</div>" --> HA
  HA --> TB
  HA --> MD
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class U,MD,TB box
  class HA yel
  class D none
  style PJ fill:#ffffff,stroke:#5b9bd5
  linkStyle 1,2,3 stroke:#343a40
```

| 要素 | 設定 | 理由 |
|---|---|---|
| チャット クライアント | `FoundryChatClient`。モデルのデプロイは `gpt-6.1-terra` | Prompt Agent `helpdesk-prompt` と同じ、プロジェクトのモデルのデプロイを利用する |
| 指示プロンプト | Prompt Agent `helpdesk-prompt` の指示プロンプトに、自作の関数の利用の規則を 1 行追加 | 回答の規則を、2 つのエージェントで共通にする |
| 自作の関数 | `check_replacement`：購入日から、買い替えの対象（4 年以上が経過）かどうかを判定する | 日付の計算は条件が明確であり、モデルの判断よりも、コードの方が確実に判定可能である |
| Toolbox | `helpdesk-tools`（既定のバージョン） | ツールの追加と変更を、コードの変更なしで反映する |

### デプロイの構成

| 設定 | 値 | 理由 |
|---|---|---|
| コードの形式 | ソース コード（ZIP） | コンテナー イメージの作成と、Azure Container Registry の準備が不要である |
| <span style='white-space:nowrap'>デプロイの手段</span> | <span style='white-space:nowrap'>Python SDK（`azure-ai-projects`）</span> | プロジェクトとモデルのデプロイは作成済みであり、エージェントのみをデプロイする（Azure Developer CLI の利点である、環境の全体の一括の作成と CI/CD は、対象外とする）。ZIP の作成、構成の定義、バージョンの作成の流れを、1 つのコードで確認可能である |
| CPU、メモリ | 0.5 コア、1 GiB | 主な処理はモデルとツールの呼び出しであり、コードの処理の負荷は小さい |
| 環境変数 | <span style='white-space:nowrap'>モデルのデプロイ、Toolbox、エージェントの名前</span> | 環境によって異なる値を、コードに記載せず、`.env` の値から指定する |
| プロトコル | Responses | 会話形式のエージェントであり、Prompt Agent と同じ方法で呼び出す |
| ランタイム | Python 3.13 | 教材のパッケージの動作を確認したバージョンである |

### ファイルの構成

**Foundry に送信するコードは `agent` フォルダーに配置し、端末で実行するスクリプトと分離する**。

```text
src/07-hosted-agent/
├── agent/                 Foundry に送信するフォルダー
│   ├── main.py            Hosted Agent のコード（localhost と Foundry の両方で実行）
│   └── requirements.txt   実行環境に導入するパッケージ（バージョンを固定）
├── deploy.py              デプロイ（端末で実行）
└── invoke.py              質問の送信（端末で実行）
```

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 64, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph PC["<div style='width:420px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>端末</b>　<span style='font-size:13px;color:rgb(73,80,87)'>src/07-hosted-agent</span></div>"]
    AGF["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>agent フォルダー</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:300px;'><b>main.py</b>：Hosted Agent のコード</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:300px;'><b>requirements.txt</b>：利用するパッケージ</div></div>"]
    IV["<div style='text-align:left;white-space:nowrap;min-width:326px;line-height:1.55;padding:4px 8px'><b>invoke.py</b>：質問の送信</div>"]
  end
  subgraph HA["<div style='width:384px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Hosted Agent</b>　<span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-hosted</span></div>"]
    VR["<div style='text-align:left;white-space:nowrap;min-width:290px;line-height:1.55;padding:4px 8px'><b>バージョン</b><br>コードと構成を保存し、実行環境で起動</div>"]
    EP["<div style='text-align:left;white-space:nowrap;min-width:290px;line-height:1.55;padding:4px 8px'><b>エンドポイント</b><br>リクエストを受け付け、回答を返却</div>"]
  end
  AGF -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>deploy.py</b><br>ZIP と構成を送信</div>" --> VR
  IV -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>Responses API</div>" --> EP
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class IV box
  class AGF yel
  class VR,EP blue
  style PC fill:#f8f9fa,stroke:#868e96
  style HA fill:#ffffff,stroke:#5b9bd5
  linkStyle 0,1 stroke:#343a40
```

### Hosted Agent のコード

`agent/main.py` は、自作の関数、チャット クライアント、Toolbox、エージェント、サーバーの 5 つの部分で構成する。

```python
# src/07-hosted-agent/agent/main.py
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
...（省略：helpdesk-prompt の指示プロンプトと同じ内容）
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
```

`ResponsesHostServer` には、エージェントではなく、エージェントを作成する関数 `build_agent` を指定する。リクエストごとに新しいエージェントを作成し、Toolbox を、そのリクエストの利用者の情報で呼び出すためである（[MS Learn：Foundry がホストするエージェント › エージェント インスタンスまたはファクトリを選択する](https://learn.microsoft.com/ja-jp/agent-framework/hosting/foundry-hosted-agent?pivots=programming-language-python#choose-an-agent-instance-or-factory)）。

`mcp.Client` の設定により、Toolbox との MCP の接続に、初期化（initialize）の手順を利用する。MCP の Python SDK は、既定では新しい版の MCP（2026-07-28）の接続を優先する。新しい版では、ツールの一覧の応答に新しい版の項目（`resultType` など）が必須となり、Toolbox の応答にこの項目が含まれない環境では、ツールの一覧の取得に失敗する。

### デプロイのコード

`deploy.py` は、`agent` フォルダーの ZIP の作成、構成の定義、バージョンの作成を、順に実行する。

```python
# src/07-hosted-agent/deploy.py
# ...（省略：import と、.env の読み込み）

AGENT_NAME = os.environ["HOSTED_AGENT_NAME"]  # エージェントの名前は、.env で指定する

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
        "HOSTED_AGENT_NAME": AGENT_NAME,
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
# ...（省略：状態が active になるまでの待機と、結果の表示）
```

## 7.3 ハンズオン

- .env を設定する
- (テスト) localhost で Hosted Agent を実行する
- Foundry に Hosted Agent をデプロイする
- (テスト) Foundry の Hosted Agent を呼び出す

### .env を設定する

`.env` を VS Code で開き、次の 3 つの値を、自身の環境の名前に書き換えて保存する。`agent/main.py` と `deploy.py` は、この値を読み込んで利用する。

書き換える前：

```text
MODEL_DEPLOYMENT_NAME=<モデルのデプロイ名>
TOOLBOX_NAME=<Toolbox の名前>
HOSTED_AGENT_NAME=<Hosted Agent の名前>
```

書き換えた後の例：

```text
MODEL_DEPLOYMENT_NAME=gpt-6.1-terra
TOOLBOX_NAME=helpdesk-tools
HOSTED_AGENT_NAME=helpdesk-hosted
```

| 項目 | 設定する値 |
|---|---|
| `MODEL_DEPLOYMENT_NAME` | 作成済みの、モデルのデプロイの名前 |
| `TOOLBOX_NAME` | 作成済みの、自身の Toolbox の名前 |
| `HOSTED_AGENT_NAME` | 新しく作成する、Hosted Agent の名前。複数人で 1 つのプロジェクトを利用する場合は、末尾に自身の番号を付ける（例：`helpdesk-hosted-01`）。同じ名前の Hosted Agent が存在する場合は、その Hosted Agent の新しいバージョンが作成される |

### (テスト) localhost で Hosted Agent を実行する

1. ターミナルで、Hosted Agent を起動する

```bash
python src/07-hosted-agent/agent/main.py
```

`Running on http://0.0.0.0:8088` と表示された後、起動したままにする。Windows で、ファイアウォールの許可を求める画面が表示された場合は、［キャンセル］を選択する。同じ端末からのアクセスには、許可は不要である。

2. 別のターミナルを開いて仮想環境を有効にし、エージェント名に `local` を指定して質問を送信する。`local` を指定すると、`invoke.py` は、localhost の Hosted Agent を呼び出す

```bash
python src/07-hosted-agent/invoke.py local "2022-10-03 に購入した開発部の PC は、買い替えの対象ですか。対象の場合は、新しい PC の仕様と上限額も教えてください。"
```

確認：自作の関数とナレッジ ベースの両方が呼び出され、買い替えの対象であることと、新しい PC の条件（高性能、上限額 400,000 円）が表示される。ナレッジ ベースのツールの名前の先頭は、接続(Connection) の名前であり、末尾の文字列は環境ごとに異なる。

```text
[ツール] check_replacement {"purchase_date":"2022-10-03"}
[ツール] kb-kb-helpdesk-4yk9j___knowledge_base_retrieve {"query_variants":["2022-10-03 に購入した開発部の PC が買い替えの対象の場合、新しい PC の仕様と上限額を教えてください。"]}
はい、購入から 4 年以上が経過しているため、買い替えの対象です。

開発業務向けの新しい PC は「高性能」区分で、仕様と上限額は次のとおりです。
- メモリ：32 GB 以上
- ストレージ：512 GB 以上
- OS：Windows 11 Pro
- 上限額：1 台あたり 400,000 円

出典：PC 購入ガイドライン
```

3. 最初のターミナルで Ctrl + C を押し、Hosted Agent を停止する

### Foundry に Hosted Agent をデプロイする

次のコマンドを実行する。2 分程度で完了する。

```bash
python src/07-hosted-agent/deploy.py
```

```text
helpdesk-hosted のバージョン 1 を作成しています。
  20 秒：creating
  31 秒：creating
  ...
デプロイが完了しました（102 秒）。
```

確認：Foundry ポータルの［エージェント］の一覧に、Hosted Agent `helpdesk-hosted` が、種類［ホスト］で表示される。

![07-02](images/ch7-02-agent-list-marked.png)
*Foundry ポータルの［エージェント］の画面。Hosted Agent と Prompt Agent が表示された状態*

コードを変更した場合は、同じコマンドを再度実行する。新しいバージョンが作成され、以降の呼び出しに利用される。

### (テスト) Foundry の Hosted Agent を呼び出す

1. エージェント名に、`.env` に設定した Hosted Agent の名前（`helpdesk-hosted`）を指定し、localhost での実行と同じ質問を送信する。最初の呼び出しは、実行環境の起動のため、10 秒程度長くかかる

```bash
python src/07-hosted-agent/invoke.py helpdesk-hosted "2022-10-03 に購入した開発部の PC は、買い替えの対象ですか。対象の場合は、新しい PC の仕様と上限額も教えてください。"
```

```bash
python src/07-hosted-agent/invoke.py helpdesk-hosted "営業部の PC のうち、2026 年 12 月 1 日の時点で買い替えの対象になる PC の資産番号と、買い替える場合の 1 台の上限額を教えてください。"
```

2. Foundry ポータルで Hosted Agent `helpdesk-hosted` を開き、プレイグラウンドのチャットで 1 つ目の質問を送信する

![07-03](images/ch7-03-playground-marked.png)
*Hosted Agent helpdesk-hosted のプレイグラウンドの画面。左に回答、右に実行環境のログが表示された状態*

3. 回答の下の［トレース］を選択し、自作の関数 `check_replacement` の［ツールの実行］を選択する

![07-04](images/ch7-04-trace-marked.png)
*トレースの詳細の画面。自作の関数の実行を選択し、入力と出力が表示された状態*

確認：次の内容を確認する。

| 確認する内容 | 結果 |
|---|---|
| localhost と Foundry で、同じ質問に対する回答の内容 | 一致する。買い替えの対象であり、上限額は 400,000 円である |
| 営業部の買い替えの対象 | `PC-009`、`PC-010`、`PC-011` であり、上限額は 200,000 円である |
| トレースの、自作の関数 `check_replacement` | 入力が `2022-10-03`、出力が「買い替えの対象」であり、処理の時間は数ミリ秒である |
| トレースの `knowledge_base_retrieve` | Toolbox を経由して、ナレッジ ベースを検索している |

# 8. Workflow のデプロイ

PC の購入申請の審査を、Microsoft Agent Framework の Workflow で実装する。審査の手順と順序をコードで定義し、Hosted Agent `purchase-workflow` としてデプロイする。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:4px solid rgb(224,49,49);padding:4px 9px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:4px solid rgb(224,49,49);padding:4px 9px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke-width:1.5px,stroke-dasharray:6 4
  style TRQ stroke:#5b9bd5,stroke-width:1.5px,stroke-dasharray:6 4
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#e03131,stroke-width:3px
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#343a40
  linkStyle 10 stroke:#343a40
```

- [8.1 基礎知識](#81-基礎知識)
  - [Workflow とは](#workflow-とは)
  - [Workflow の構成](#workflow-の構成)
- [8.2 設計](#82-設計)
  - [審査の手順](#審査の手順)
  - [ファイルの構成](#ファイルの構成-1)
  - [Workflow のコード](#workflow-のコード)
- [8.3 ハンズオン](#83-ハンズオン)
  - [.env を設定する](#env-を設定する-1)
  - [(テスト) localhost で Workflow を実行する](#テスト-localhost-で-workflow-を実行する)
  - [Foundry に Workflow をデプロイする](#foundry-に-workflow-をデプロイする)
  - [(テスト) Foundry の Workflow を呼び出す](#テスト-foundry-の-workflow-を呼び出す)

## 8.1 基礎知識

### Workflow とは

**Workflow は、処理の手順、順序、条件分岐、繰り返しをコードで事前に定義し、定義した経路に沿って実行する、決定論的な処理の仕組みである**。エージェントでは、登録したツールの中から、利用するツールと順序を、モデルが実行のたびに判断する（[MS Learn：Workflows › インテリジェンスのスペクトル](https://learn.microsoft.com/ja-jp/agent-framework/journey/workflows#the-intelligence-spectrum)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 1, "nodeSpacing": 22, "rankSpacing": 36, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph W["<div style='width:1614px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Workflow</b>：手順、順序、条件分岐、繰り返しを、コードで事前に定義</div>"]
    direction LR
    QW["<div style='text-align:center;white-space:nowrap;min-width:80px;line-height:1.55;padding:14px 14px'><b>リクエスト</b></div>"]
    W1["<div style='text-align:center;white-space:nowrap;min-width:116px;line-height:1.55;padding:14px 14px'><b>入力の検査</b><br>コードで処理</div>"]
    D{"<div style='text-align:center;white-space:nowrap;line-height:1.55'><b>内容の分類</b><br>モデルが判断</div>"}
    B1["<div style='text-align:center;white-space:nowrap;min-width:150px;line-height:1.55;padding:14px 14px'><b>回答の作成</b><br>エージェントで処理</div>"]
    B2["<div style='text-align:center;white-space:nowrap;min-width:150px;line-height:1.55;padding:14px 14px'><b>担当者への通知</b><br>コードで処理</div>"]
    C{"<div style='text-align:center;white-space:nowrap;line-height:1.55'><b>回答の確認</b><br>モデルが判断</div>"}
    W3["<div style='text-align:center;white-space:nowrap;min-width:120px;line-height:1.55;padding:14px 14px'><b>結果の記録</b><br>コードで処理</div>"]
    RW["<div style='text-align:center;white-space:nowrap;min-width:80px;line-height:1.55;padding:14px 14px'><b>結果</b></div>"]
  end
  subgraph A["<div style='width:1615px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>エージェント</b>：手順を事前に定義せず、モデルが実行のたびに判断</div>"]
    direction LR
    QA["<div style='text-align:center;white-space:nowrap;min-width:80px;line-height:1.55;padding:14px 14px'><b>リクエスト</b></div>"]
    AG["<div style='white-space:nowrap;width:1238px'><div style='height:47px'></div><div style='width:1238px;box-sizing:border-box;text-align:center;background:rgb(231,245,255);border:1px solid rgb(25,113,194);padding:12px 8px;line-height:1.55'><b>エージェント</b><br>モデルが、利用するツール、回数、順序を判断</div><div style='height:47px;display:flex;justify-content:space-around;align-items:flex-start'><div style='display:flex;flex-direction:column;align-items:center'><div style='width:1px;height:10px;background:rgb(52,58,64)'></div><div style='width:170px;box-sizing:border-box;text-align:center;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:5px 8px;line-height:1.5'><b>ツール A</b></div></div><div style='display:flex;flex-direction:column;align-items:center'><div style='width:1px;height:10px;background:rgb(52,58,64)'></div><div style='width:170px;box-sizing:border-box;text-align:center;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:5px 8px;line-height:1.5'><b>ツール B</b></div></div><div style='display:flex;flex-direction:column;align-items:center'><div style='width:1px;height:10px;background:rgb(52,58,64)'></div><div style='width:170px;box-sizing:border-box;text-align:center;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:5px 8px;line-height:1.5'><b>ツール C</b></div></div></div></div>"]
    RA["<div style='text-align:center;white-space:nowrap;min-width:80px;line-height:1.55;padding:14px 14px'><b>回答</b></div>"]
  end
  QA --> AG
  AG --> RA
  QW --> W1
  W1 --> D
  D -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>質問</div>" --> B1
  D -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>依頼</div>" --> B2
  B1 --> C
  C -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>フィードバック</div>" --> B1
  C -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>合格</div>" --> W3
  B2 ---> W3
  W3 --> RW
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class QA,RA,QW,RW box
  class AG none
  class W1,B2,W3 gray
  class D,B1,C blue
  style A fill:#ffffff,stroke:#868e96
  style W fill:#ffffff,stroke:#1971c2
  linkStyle 0,1,2,3,4,5,6,7,8,9,10 stroke:#343a40
  linkStyle 4,5,6,7,8,9 interpolate basis
```

- **エージェント**：1 つのエージェントに、複数のツールを並べて登録する。利用するツール、回数、順序は、モデルが実行のたびに判断するため、事前には決まらない。質問への回答、調査などの、手順が事前に決まらない処理に適する
- **Workflow**：条件分岐や繰り返しを含む処理の経路を、事前に定義する。内容の分類、文章の作成、確認などの一部の手順に、モデルやエージェントを利用し、その結果に応じて、次の手順に進む経路や、フィードバックを渡して前の手順に戻る経路を選択する。審査、承認、報告書の作成などの、手順が決まった処理に適する。手順の漏れがなく、処理の結果を手順ごとに確認可能である
- **決定論的な処理の範囲**：処理の経路の定義と、コードで処理する手順の結果である。モデルの分類や、エージェントが作成する文章は、実行のたびに変わる可能性がある。その場合も、処理は、定義した経路の中だけで進む

複数のエージェントを連携させる定型の Workflow として、順次、並行、ハンドオフ、グループ チャット、Magentic も用意されている（[MS Learn：ワークフロー オーケストレーション](https://learn.microsoft.com/ja-jp/agent-framework/workflows/orchestrations/)）。

### Workflow の構成

**Workflow は、処理の手順である Executor と、手順を結ぶ Edge で構成する**（[MS Learn：ワークフローの概念 › グラフとランタイム モデル](https://learn.microsoft.com/ja-jp/agent-framework/concepts/workflows/?pivots=programming-language-python#graph-and-runtime-model)）。

- **Executor**：1 つの手順である。入力を受け取り、処理を実行して、結果を次の Executor に渡す。処理の内容は、コードのみの処理と、エージェントの呼び出しのどちらも可能である
- **Edge**：どの Executor の結果を、どの Executor に渡すかの定義である。条件を指定すると、結果の内容に応じて、渡す先の Executor を切り替える（[MS Learn：エッジ › 条件付きエッジ](https://learn.microsoft.com/ja-jp/agent-framework/concepts/workflows/edges?pivots=programming-language-python#conditional-edges)）。前の Executor を渡す先に指定すると、処理を繰り返す

次の図とコードは、2 つの Executor を順に実行する、最小の構成の例である。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 26, "rankSpacing": 56, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  I["<div style='text-align:center;white-space:nowrap;min-width:70px;line-height:1.55;padding:4px 8px'><b>入力</b><br>hello</div>"]
  subgraph W["<div style='width:648px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Workflow</b></div>"]
    E1["<div style='text-align:left;white-space:nowrap;min-width:190px;line-height:1.55;padding:4px 8px'><b>Executor</b><br><span style='font-size:13px;color:rgb(73,80,87)'>to_upper</span><br>大文字に変換</div>"]
    E2["<div style='text-align:left;white-space:nowrap;min-width:190px;line-height:1.55;padding:4px 8px'><b>Executor</b><br><span style='font-size:13px;color:rgb(73,80,87)'>add_mark</span><br>記号を追加</div>"]
  end
  O["<div style='text-align:center;white-space:nowrap;min-width:70px;line-height:1.55;padding:4px 8px'><b>結果</b><br>HELLO!</div>"]
  I --> E1
  E1 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>Edge</b></div>" --> E2
  E2 --> O
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class I,O box
  class E1,E2 gray
  style W fill:#ffffff,stroke:#1971c2
  linkStyle 0,1,2 stroke:#343a40
```

```python
import asyncio

from agent_framework import WorkflowBuilder, WorkflowContext, executor

# 最初の Executor：関数に @executor を付ける。send_message で、結果を次の Executor に渡す
@executor(id="to_upper")
async def to_upper(text: str, ctx: WorkflowContext[str]) -> None:
    await ctx.send_message(text.upper())

# 最後の Executor：yield_output で、Workflow の結果を返す
@executor(id="add_mark")
async def add_mark(text: str, ctx: WorkflowContext[None, str]) -> None:
    await ctx.yield_output(f"{text}!")

# Workflow：最初の Executor、結果を返す Executor、実行の順序（Edge）を定義する
workflow = (
    WorkflowBuilder(start_executor=to_upper, output_from=[add_mark])
    .add_edge(to_upper, add_mark)
    .build()
)

async def main() -> None:
    # 実行：最初の Executor に入力を渡し、結果を取得する
    result = await workflow.run("hello")
    print(result.get_outputs())  # ['HELLO!'] と表示される

asyncio.run(main())
```

`ResponsesHostServer` に Workflow を指定すると、エージェントと同じ Responses API の形式で公開する。呼び出し元は、エージェントと Workflow を区別せずに呼び出す（[MS Learn：Foundry がホストするエージェント › Responses を使用してネイティブ ワークフローをホストする](https://learn.microsoft.com/ja-jp/agent-framework/hosting/foundry-hosted-agent?pivots=programming-language-python#host-a-native-workflow-with-responses)）。

## 8.2 設計

### 審査の手順

**申請の文章を受け取り、4 つの手順で審査する。規則が明確な手順はコードで、文章の理解が必要な手順はエージェントで処理する**。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 34, "rankSpacing": 44, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  RQ["<div style='text-align:center;white-space:nowrap;min-width:70px;line-height:1.55;padding:4px 8px'><b>購入申請</b></div>"]
  N1["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>1　購入日の検査</b><br><span style='font-size:13px;color:rgb(73,80,87)'>check_date</span><br>コードで、経過年数を判定</div>"]
  UP["<div style='width:1px;height:40px'></div>"]
  N2["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>2　規則との照合</b><br><span style='font-size:13px;color:rgb(73,80,87)'>check_policy</span><br>PC 購入ガイドラインを検索</div>"]
  NG["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>差し戻し</b><br>買い替えの対象外の場合</div>"]
  N3["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>3　仕様の確認</b><br><span style='font-size:13px;color:rgb(73,80,87)'>check_spec</span><br>MS Learn を検索</div>"]
  N4["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>4　判定</b><br><span style='font-size:13px;color:rgb(73,80,87)'>decide</span><br>1〜3 の記録をもとに判断</div>"]
  OK["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>審査の結果</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:120px;'>課長の承認に進む</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:120px;'>部長の承認に進む</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:120px;'>差し戻し</div></div>"]
  RQ --> N1
  N1 ~~~ UP
  N1 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>対象</div>" --> N2
  N1 --> NG
  N2 --> N3
  N3 --> N4
  N4 --> OK
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class RQ,OK,NG box
  class N1 gray
  class N2,N3,N4 blue
  class UP none
  linkStyle 0,2,3,4,5,6 stroke:#343a40
  linkStyle 3 interpolate basis
```

| 手順 | 処理の方法 | 理由 |
|---|---|---|
| 1　購入日の検査 | Python のコード | 判定の規則（購入から 4 年以上）が明確であり、モデルは不要である。対象外の場合は、以降の手順を実行せず、費用と時間を削減する |
| 2　規則との照合 | エージェント（ナレッジ ベース） | 申請の内容と、PC 購入ガイドラインに文章で記載された規則の照合に、モデルの理解が必要である |
| 3　仕様の確認 | エージェント（ナレッジ ベース） | Windows 11 の最小要件を MS Learn で検索し、社内の規則とは別に確認する |
| 4　判定 | エージェント（ツールなし） | 手順 1〜3 の記録だけを根拠に判断し、根拠のない情報の追加を防止する |

判定の基準は、指示プロンプトに明記する。基準がない場合は、同じ申請でも結果が変わる可能性がある。

| 判定 | 基準 |
|---|---|
| 課長の承認に進む | すべての項目が規則と最小要件に適合し、課長の承認が必要である |
| 部長の承認に進む | すべての項目が規則と最小要件に適合し、部長の承認が必要である |
| 差し戻し | 規則または最小要件に適合しない項目がある |

### ファイルの構成

ファイルの構成と、デプロイの構成（コードの形式、デプロイの手段、CPU とメモリ、ランタイム）は、Hosted Agent `helpdesk-hosted` と同じである。`deploy.py` は、エージェントの名前に、`.env` の `WORKFLOW_AGENT_NAME` の値を利用する。

```text
src/08-workflow/
├── agent/                 Foundry に送信するフォルダー
│   ├── main.py            Workflow のコード（localhost と Foundry の両方で実行）
│   └── requirements.txt   実行環境に導入するパッケージ（バージョンを固定）
├── deploy.py              デプロイ（端末で実行）
└── invoke.py              申請の送信（端末で実行）
```

### Workflow のコード

`agent/main.py` は、エージェントを実行する関数、4 つの手順（Executor）、手順の順序、サーバーで構成する。

```python
# src/08-workflow/agent/main.py
# ...（省略：import、MCP の接続の設定（helpdesk-hosted と同じ）、.env の読み込み、プロジェクトのエンドポイントと認証の設定）

# エージェントで処理する手順ごとの、指示プロンプト
POLICY_INSTRUCTIONS = """...（省略：購入する PC の内容を、社内の PC 購入ガイドラインで検索し、照合する）"""
SPEC_INSTRUCTIONS = """...（省略：Windows 11 の最小要件を MS Learn で検索し、PC の仕様を確認する）"""
DECISION_INSTRUCTIONS = """...（省略：審査の記録だけを根拠に、判定の基準に従って判定する）"""

async def run_agent(name: str, instructions: str, message: str, use_toolbox: bool) -> str:
    """指示プロンプトとツールを設定したエージェントを実行し、回答の文章を返す。"""
    # ...（省略：Toolbox とチャット クライアントの定義。helpdesk-hosted と同じ）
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
```

## 8.3 ハンズオン

- .env を設定する
- (テスト) localhost で Workflow を実行する
- Foundry に Workflow をデプロイする
- (テスト) Foundry の Workflow を呼び出す

### .env を設定する

`.env` を VS Code で開き、次の値を、新しく作成する Workflow の名前に書き換えて保存する。複数人で 1 つのプロジェクトを利用する場合は、末尾に自身の番号を付ける（例：`purchase-workflow-01`）。モデルのデプロイと Toolbox は、Hosted Agent `helpdesk-hosted` と同じ設定を利用するため、変更は不要である。

書き換える前：

```text
WORKFLOW_AGENT_NAME=<Workflow の名前>
```

書き換えた後の例：

```text
WORKFLOW_AGENT_NAME=purchase-workflow
```

### (テスト) localhost で Workflow を実行する

1. ターミナルで、Workflow を起動する

```bash
python src/08-workflow/agent/main.py
```

2. 別のターミナルを開いて仮想環境を有効にし、買い替えの条件を満たさない申請を送信する

```bash
python src/08-workflow/invoke.py local "現在の PC の購入日：2025-10-06、購入する PC：高性能（開発用）、メモリ：32 GB、ストレージ：512 GB、TPM：2.0、OS：Windows 11 Pro、金額：350,000 円"
```

確認：手順 1 で終了し、2 秒程度で差し戻しの結果が表示される。

```text
判定：差し戻し
理由：購入日「2025-10-06」が、買い替えの条件（購入から 4 年以上が経過）を満たさない。
```

3. 最初のターミナルで Ctrl + C を押し、Workflow を停止する

### Foundry に Workflow をデプロイする

次のコマンドを実行する。2 分程度で完了する。

```bash
python src/08-workflow/deploy.py
```

確認：「デプロイが完了しました」と表示され、Foundry ポータルの［エージェント］の一覧に Workflow `purchase-workflow` が表示される。

### (テスト) Foundry の Workflow を呼び出す

1. エージェント名に、`.env` に設定した Workflow の名前（`purchase-workflow`）を指定し、内容の異なる 2 つの申請を送信する。4 つの手順を順に実行するため、30 秒程度かかる

```bash
python src/08-workflow/invoke.py purchase-workflow "現在の PC の購入日：2022-06-06、購入する PC：標準（営業用）、メモリ：16 GB、ストレージ：256 GB、TPM：2.0、OS：Windows 11 Pro、金額：180,000 円"
```

```bash
python src/08-workflow/invoke.py purchase-workflow "現在の PC の購入日：2022-10-03、購入する PC：高性能（開発用）、メモリ：32 GB、ストレージ：512 GB、TPM：2.0、OS：Windows 11 Pro、金額：350,000 円"
```

確認：申請の内容に応じて、判定が変わる。

| 申請 | 判定 | 理由 |
|---|---|---|
| 2022-06-06 に購入、標準、180,000 円 | 課長の承認に進む | すべての項目が規則と最小要件に適合し、金額が 200,000 円以下である |
| 2022-10-03 に購入、高性能、350,000 円 | 部長の承認に進む | すべての項目が規則と最小要件に適合し、金額が 200,000 円を超える |
| 2025-10-06 に購入、高性能、350,000 円 | 差し戻し | 購入から 4 年が経過していない |

2. Foundry ポータルで Workflow `purchase-workflow` を開き、プレイグラウンドのチャットで、2 つ目の申請と同じ内容を送信する

![08-01](images/ch8-01-playground-marked.png)
*Workflow purchase-workflow のプレイグラウンドの画面。審査の結果が表示された状態*

3. 回答の下の［トレース］を選択する。各手順の左の記号を選択して内訳を折りたたむと、4 つの手順が順に表示される

![08-02](images/ch8-02-trace-marked.png)
*トレースの詳細の画面。4 つの手順の実行の順序と所要時間が表示された状態*

確認：4 つの手順（`check_date`、`check_policy`、`check_spec`、`decide`）が順に実行され、モデルを利用しない購入日の検査 `check_date` の所要時間は数ミリ秒である。規則との照合 `check_policy` の内訳を展開すると、ナレッジ ベースの検索の語句と結果を確認可能である。

# 9. （オプション） MCP サーバーのホスト

PC の購入申請を管理する MCP サーバーを、Azure Functions に作成する。localhost で動作を確認した後、Azure にデプロイし、Toolbox に追加して、エージェントから利用する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke:#e03131,stroke-width:4px
  style TRQ stroke:#e03131,stroke-width:4px
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#e03131,stroke-width:3px
  linkStyle 10 stroke:#343a40
```

- [9.1 基礎知識](#91-基礎知識)
  - [MCP サーバーの仕組み](#mcp-サーバーの仕組み)
  - [MCP サーバーのホスト先](#mcp-サーバーのホスト先)
  - [Azure Functions の MCP サーバー](#azure-functions-の-mcp-サーバー)
  - [Azure Functions のホスティング プラン](#azure-functions-のホスティング-プラン)
  - [Azure Functions のデプロイの方法](#azure-functions-のデプロイの方法)
- [9.2 設計](#92-設計)
  - [MCP サーバーの構成](#mcp-サーバーの構成)
  - [ロールの割り当て](#ロールの割り当て-3)
  - [前提となるリソース プロバイダー](#前提となるリソース-プロバイダー)
  - [ファイルの構成](#ファイルの構成-2)
  - [MCP サーバーのコード](#mcp-サーバーのコード)
  - [MCP クライアントのコード](#mcp-クライアントのコード)
- [9.3 ハンズオン](#93-ハンズオン)
  - [Azure Functions Core Tools をインストールする](#azure-functions-core-tools-をインストールする)
  - [(テスト) localhost で MCP サーバーを実行する](#テスト-localhost-で-mcp-サーバーを実行する)
  - [Azure Functions を作成する](#azure-functions-を作成する)
  - [Azure Functions にコードをデプロイする](#azure-functions-にコードをデプロイする)
  - [(テスト) Azure の MCP サーバーを呼び出す](#テスト-azure-の-mcp-サーバーを呼び出す)
  - [Toolbox に MCP サーバーを追加する](#toolbox-に-mcp-サーバーを追加する)
  - [(テスト) エージェントから MCP サーバーを呼び出す](#テスト-エージェントから-mcp-サーバーを呼び出す)

## 9.1 基礎知識

### MCP サーバーの仕組み

MCP サーバーは、ツールの定義（名前、説明、引数の形式）と、ツールの処理を提供するサーバーである。**エージェントは、接続時に MCP サーバーからツールの定義を読み込み、モデルが選択したツールを、MCP サーバーで実行する**。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "sequence": {"mirrorActors": false, "actorFontSize": 16, "actorFontWeight": 700, "noteAlign": "left", "width": 250, "height": 46, "actorMargin": 200, "messageMargin": 27, "noteMargin": 8, "boxMargin": 10, "actorFontFamily": "trebuchet ms, verdana, arial, sans-serif", "messageFontFamily": "trebuchet ms, verdana, arial, sans-serif", "noteFontFamily": "trebuchet ms, verdana, arial, sans-serif"}, "themeVariables": {"actorLineColor": "#868e96", "noteBkgColor": "#f1f3f5", "noteBorderColor": "#ced4da", "signalColor": "#343a40", "signalTextColor": "#212529"}, "themeCSS": "rect.actor[name=S]{fill:#fff9db !important;stroke:#e0b400 !important;stroke-width:1px !important} rect.actor[name=C]{fill:#f8f9fa !important;stroke:#868e96 !important;stroke-width:1px !important} rect.actor[name=M]{fill:#e7f5ff !important;stroke:#1971c2 !important;stroke-width:1px !important} .noteText{font-weight:700 !important}"}}%%
sequenceDiagram
  participant M as モデル
  participant C as エージェント（MCP クライアント）
  participant S as MCP サーバー
  Note over M,S: 1. 接続と初期化
  C->>S: 接続（リモートは Streamable HTTP、ローカルは stdio）
  C->>S: initialize
  S-->>C: 対応するバージョンと機能
  Note over M,S: 2. ツールの定義の読み込み
  C->>S: tools/list
  S-->>C: ツールの定義（名前、説明、引数の形式）
  Note over M,S: 3. ツールの実行
  C->>M: 利用者の依頼、ツールの定義
  M-->>C: 実行するツールと引数
  C->>S: tools/call（ツールの名前、引数）
  S-->>C: 実行の結果
  C->>M: 実行の結果
  M-->>C: 利用者への回答
```

- **接続と初期化**：リモートの MCP サーバーには Streamable HTTP、端末で動作する MCP サーバーには stdio（標準入出力）で接続し、対応する仕様のバージョンと機能を確認する。2026-07-28 版の仕様では、`initialize` が廃止され、リクエストごとに通知する方式に変更された（[Model Context Protocol：Key Changes › Major changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)）
- **ツールの定義の読み込み**：エージェントは、MCP サーバーが提供するすべてのツールの定義を取得する。ツールの追加や変更は、次回の接続時に反映されるため、エージェントのコードの変更は不要である
- **ツールの実行**：モデルは、利用者の依頼と、ツールの名前と説明をもとに、実行するツールと引数を判断する。エージェントは、MCP サーバーでツールを実行し、結果をモデルに渡す

### MCP サーバーのホスト先

リモートの MCP サーバーは、Azure の複数のサービスでホスト可能である。ホスト先は、ツールとして公開する処理に応じて選択する（[MS Learn：MCP サーバーの Azure サービスを選択する › シナリオ別に選択する](https://learn.microsoft.com/ja-jp/azure/container-apps/mcp-choosing-azure-service#choose-by-scenario)）。

| ツールとして公開する処理 | ホスト先 | 詳細 |
|---|---|---|
| **<span style='white-space:nowrap'>1 回の呼び出しで完結する、独立した処理（サーバーレス）</span>**<br>例：在庫の照会、通知の送信 | <span style='white-space:nowrap'>Azure Functions</span> | ツールごとに実装した関数を、呼び出しに応じて実行する。サーバーの管理は不要である |
| **稼働中の Web アプリや REST API の機能**<br>例：予約システム、受注システム | <span style='white-space:nowrap'>App Service</span> | 稼働中の Web アプリに MCP の SDK を追加し、既存の処理をツールとして公開する。OpenAPI の定義がある REST API は、コードの変更なしで公開可能である（プレビュー） |
| **コンテナーでの実行が必要な処理**<br>例：専用のライブラリによるファイルの変換 | <span style='white-space:nowrap'>Container Apps</span> | MCP の SDK で実装した MCP サーバーを、コンテナーで実行する。言語とライブラリの制約がなく、複数の MCP サーバーの連携にも対応する |
| **<span style='white-space:nowrap'>モデルが生成したコードの実行（Code Interpreter）</span>**<br>例：データの分析、シェルのコマンド | <span style='white-space:nowrap'>Container Apps の動的セッション</span> | 隔離した環境で、Python のコードとシェルのコマンドを実行する。組み込みのツールを利用するため、MCP サーバーの実装は不要である |

### Azure Functions の MCP サーバー

**Azure Functions には、関数を MCP サーバーのツールとして公開する、MCP 拡張機能がある**（[MS Learn：Azure Functions のモデル コンテキスト プロトコル バインドの概要](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-bindings-mcp)）。エージェントとの通信は MCP 拡張機能が処理するため、実装の対象は、ツールの処理のみである。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 26, "rankSpacing": 64, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  C["<div style='text-align:left;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>エージェント</b><br>MCP クライアント</div>"]
  subgraph F["<div style='width:721px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Azure Functions</b>　MCP サーバー</div>"]
    E["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>MCP 拡張機能</b><br>・接続の受け付け<br>・ツールの定義の返却<br>・関数の呼び出し</div>"]
    T["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>関数</b>　1 つの関数が、1 つのツール</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:190px;'>ツール A の処理</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:190px;'>ツール B の処理</div></div>"]
  end
  D["<div style='text-align:left;white-space:nowrap;min-width:200px;line-height:1.55;padding:4px 8px'><b>データベース、API など</b></div>"]
  C -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>MCP</div>" --> E
  E --> T
  T --> D
  classDef box fill:#ffffff,stroke:#495057
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#f0f5ee,stroke:#2e7d32
  classDef gray fill:#f8f9fa,stroke:#868e96
  classDef none fill:none,stroke:none
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class C,E,T,D box
  style F fill:#fff9db,stroke:#e0b400
  linkStyle 0,1,2 stroke:#343a40
```

**<最小の実装>**

次のコードは、1 つのツールを公開する例である。

```python
import azure.functions as func

app = func.FunctionApp()

# ツール：関数に @app.mcp_tool() を付ける。関数の名前と説明が、ツールの名前と説明になる
@app.mcp_tool()
@app.mcp_tool_property(arg_name="name", description="挨拶する相手の名前")
def hello(name: str) -> str:
    """指定した相手に、挨拶を返す。"""
    return f"こんにちは、{name} さん。"
```

**<localhost での実行>**

Azure Functions Core Tools を利用すると、Azure にデプロイするコードを、デプロイの前に localhost で実行可能である（[MS Learn：Core Tools を使用してローカルで Azure Functions を開発する › Functions ランタイムを開始する](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-run-local?pivots=programming-language-python#start)）。Azure Functions の動作には、実行の管理のデータを保存するストレージが必須であり（[MS Learn：Azure Functions のストレージに関する考慮事項 › ストレージ アカウントの要件](https://learn.microsoft.com/ja-jp/azure/azure-functions/storage-considerations#storage-account-requirements)）、localhost では、エミュレーターの Azurite を利用する。

| 項目 | localhost | Azure |
|---|---|---|
| 関数の実行 | Azure Functions Core Tools（`func start`） | Azure Functions |
| <span style='white-space:nowrap'>MCP のエンドポイント</span> | `http://localhost:7071/runtime/webhooks/mcp` | `https://<既定のドメイン>/runtime/webhooks/mcp` |
| 認証 | なし | キー（`mcp_extension`）。キーのないリクエストは、既定で拒否される（[MS Learn：Azure Functions のモデル コンテキスト プロトコル バインドの概要 › MCP サーバーに接続する](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-bindings-mcp?pivots=programming-language-python#connect-to-your-mcp-server)） |
| ストレージ | Azurite | ストレージ アカウント |
| 設定 | `local.settings.json` | 環境変数 |

### Azure Functions のホスティング プラン

ホスティング プランは、関数を実行するインスタンスの増減の方法と、料金を決める設定である。**新しく作成する場合は、フレックス従量課金を標準とし、要件に応じて、ほかのプランを選択する**（[MS Learn：Azure Functions ホスティング オプション › プランの概要](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-scale#overview-of-plans)）。

| プラン | 適する用途 | インスタンスの増減 | 料金 |
|---|---|---|---|
| <span style='white-space:nowrap'>フレックス従量課金</span> | 利用の量が変動する処理、利用がない時間の料金を避ける処理 | 自動。リクエストがない場合は、0 になる | 実行の回数と、実行中のメモリの量 |
| <span style='white-space:nowrap'>Premium</span> | 起動の待ち時間（コールド スタート）を避ける処理 | 自動。1 つ以上を、常に維持する | 割り当てた CPU とメモリの時間 |
| <span style='white-space:nowrap'>専用（App Service プラン）</span> | 利用中の App Service プランを共用する場合 | 手動、または設定した規則 | App Service プランの料金（固定） |
| <span style='white-space:nowrap'>Container Apps</span> | コンテナー イメージで、関数をデプロイする場合 | 自動。最小の数を設定する | Container Apps の料金 |
| <span style='white-space:nowrap'>従量課金（旧来のプラン）</span> | 作成済みの環境を継続する場合 | 自動。リクエストがない場合は、0 になる | 実行の回数、時間、メモリの量 |

### Azure Functions のデプロイの方法

**開発中は端末のツール、本番環境では CI/CD のパイプラインを利用する。Azure のリソースの作成も含める場合は、Azure Developer CLI を利用する**（[MS Learn：Azure Functions のデプロイ テクノロジ › デプロイ方法](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-deployment-technologies#deployment-methods)）。いずれの方法も、関数のコードと、パッケージの一覧を送信し、Python のパッケージは、Azure で導入される（リモート ビルド）。

| 適する場面 | デプロイの方法 | 操作 |
|---|---|---|
| **開発中に、ターミナルからデプロイする**<br><span style='white-space:nowrap'>localhost で動作を確認した後、同じツールでデプロイする</span> | <span style='white-space:nowrap'>Azure Functions Core Tools</span> | `func azure functionapp publish` を実行する（[MS Learn：Core Tools を使用してローカルで Azure Functions を開発する › プロジェクト ファイルのデプロイ](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-run-local?pivots=programming-language-python#project-file-deployment)） |
| **開発中に、エディターからデプロイする**<br><span style='white-space:nowrap'>コードの編集、デバッグ、デプロイを、1 つの画面で実施する</span> | <span style='white-space:nowrap'>VS Code の拡張機能</span> | 拡張機能の画面で、デプロイ先を選択する（[MS Learn：Visual Studio Code を使用して Azure Functions を開発する › プロジェクト ファイルのデプロイ](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-develop-vs-code?pivots=programming-language-python#republish-project-files)） |
| **デプロイを、スクリプトに組み込む**<br><span style='white-space:nowrap'>設定の変更など、ほかの Azure の操作と合わせて実行する</span> | <span style='white-space:nowrap'>Azure CLI</span> | コードを ZIP にまとめ、`az functionapp deployment source config-zip` を実行する |
| **本番環境に、継続的にデプロイする**<br><span style='white-space:nowrap'>リポジトリの変更を契機に、テストと承認を経て実行する</span> | <span style='white-space:nowrap'>GitHub Actions、Azure Pipelines</span> | テスト、承認、デプロイの手順を、パイプラインとして定義する（[MS Learn：GitHub Actions を使って Azure Functions にデプロイ](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-how-to-github-actions)） |
| **環境の全体を構築する**<br>ストレージ アカウントやロールも含めて、開発、検証、本番の環境を、同じ構成で作成する | <span style='white-space:nowrap'>Azure Developer CLI（`azd`）</span> | リソースの定義とコードの場所を `azure.yaml` に記載し、`azd up` を実行する（[MS Learn：Azure Functions を使用してカスタム リモート MCP サーバーを構築する › Azure にデプロイする](https://learn.microsoft.com/ja-jp/azure/azure-functions/scenario-custom-remote-mcp-server?pivots=programming-language-python#deploy-to-azure)） |

## 9.2 設計

### MCP サーバーの構成

**購入申請の一覧の表示、登録、承認の 3 つのツールを、Azure Functions の MCP サーバーとして実装し、Toolbox `helpdesk-tools` に追加する。Toolbox から MCP サーバーへの接続(Connection) では、キーベースの認証を利用する**。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 26, "rankSpacing": 70, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph PJ["<div style='width:524px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b>　<span style='font-size:13px;color:rgb(73,80,87)'>proj-fdyagenthandson</span></div>"]
    AG["<div style='text-align:left;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>エージェント</b><br><span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-prompt</span></div>"]
    TB["<div style='text-align:left;white-space:nowrap;min-width:140px;line-height:1.55;padding:4px 8px'><b>Toolbox</b><br><span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-tools</span></div>"]
  end
  subgraph F["<div style='width:392px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Azure Functions</b>　<span style='font-size:13px;color:rgb(73,80,87)'>func-fdyagenthandson</span></div>"]
    T["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>MCP サーバーのツール</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:270px;'><b>list_requests</b><br>申請の一覧を表示</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:270px;'><b>submit_request</b><br>申請を登録</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(224,180,0);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:270px;'><b>approve_request</b><br>申請を承認</div></div>"]
  end
  ST["<div style='text-align:left;white-space:nowrap;min-width:190px;line-height:1.55;padding:4px 8px'><b>ストレージ アカウント</b><br><span style='font-size:13px;color:rgb(73,80,87)'>stfdyagenthandson</span><br>申請の保存先</div>"]
  AG --> TB
  TB -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 10px;background:rgb(243,240,255);border:1px solid rgb(112,72,232)'><b>接続(Connection)</b><br>認証：キーベース</div>" --> T
  T --> ST
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class AG,TB,T box
  class ST box
  style PJ fill:#ffffff,stroke:#5b9bd5
  style F fill:#fff9db,stroke:#e0b400
  linkStyle 0,1,2 stroke:#343a40
```

| ツール | 引数 | 処理 |
|---|---|---|
| `list_requests` | なし | 登録済みの申請の一覧を返却する |
| `submit_request` | 買い替える PC の資産番号、購入する PC の金額 | 申請を登録し、状態を「承認待ち」とする |
| `approve_request` | 申請の番号 | 申請の状態を「承認済み」に変更する |

| 設定 | 値 | 理由 |
|---|---|---|
| ホスト先 | Azure Functions | 3 つのツールは、1 回の呼び出しで完結する、独立した処理である |
| ホスティング プラン | フレックス従量課金 | 利用がない時間の料金が発生しない |
| 申請の保存先 | ストレージ アカウントの Blob | Azure Functions に必須のストレージ アカウントを利用し、リソースの追加を不要とする |
| 実行の記録の送信先 | エージェントと同じ Application Insights | エージェントのトレースと MCP サーバーの実行の記録を、同じ場所で確認する |
| デプロイの方法 | <span style='white-space:nowrap'>Azure Functions Core Tools</span> | localhost で動作を確認した後、同じツールでデプロイする |
| <span style='white-space:nowrap'>接続(Connection) の認証</span> | キーベース | Azure Functions の既定の認証である。すべての利用者が、共通のキーで MCP サーバーを呼び出す |
| ツールの承認 | 自動承認 | 確認の操作なしに、ツールを実行する |

### ロールの割り当て

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 40, "rankSpacing": 150, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph WAI[" "]
  subgraph AI["<div style='width:500px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Application Insights</b>　<span style='font-size:13px;color:rgb(73,80,87)'>foundry-fdyagenthandson-appinsights</span></div>"]
    R2["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>監視メトリック発行者</b><br>実行の記録の送信</div>"]
  end
  end
  subgraph WST[" "]
  subgraph ST["<div style='width:500px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ストレージ アカウント</b>　<span style='font-size:13px;color:rgb(73,80,87)'>stfdyagenthandson</span></div>"]
    R1["<div style='text-align:left;white-space:nowrap;min-width:300px;line-height:1.55;padding:4px 8px'><b>ストレージ BLOB データ所有者</b><br>コードと申請のデータの読み取り、書き込み</div>"]
  end
  end
  MI["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>Azure Functions のマネージド ID</b><br><span style='font-size:13px;color:rgb(73,80,87)'>func-fdyagenthandson-uami</span><br>サービス プリンシパル</div>"]
  MI <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><span style='display:inline-block;min-width:22px;height:22px;line-height:22px;border-radius:11px;background:rgb(52,58,64);color:white;text-align:center;font-weight:bold;margin-right:8px'>1</span>割り当て</div>" --> R1
  MI <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><span style='display:inline-block;min-width:22px;height:22px;line-height:22px;border-radius:11px;background:rgb(52,58,64);color:white;text-align:center;font-weight:bold;margin-right:8px'>2</span>割り当て</div>" --> R2
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  style WAI fill:none,stroke:none
  class R2 box
  style AI fill:#f0f5ee,stroke:#2e7d32
  style WST fill:none,stroke:none
  class R1 box
  style ST fill:#f0f5ee,stroke:#2e7d32
  class MI pr
  linkStyle 0 stroke:#343a40,marker-end:none
  linkStyle 1 stroke:#343a40,marker-end:none
```

| # | スコープ<br><span style='white-space:nowrap'>（アクセス制御 (IAM) を設定するリソース）</span> | ロール | セキュリティ プリンシパル<br>（割り当て先） | 用途 |
|---|---|---|---|---|
| 1 | ストレージ アカウント<br>`stfdyagenthandson` | <span style='white-space:nowrap'>ストレージ BLOB データ所有者</span> | <span style='white-space:nowrap'>Azure Functions のマネージド ID</span><br>（サービス プリンシパル） | デプロイしたコードと、申請のデータの読み取りと書き込み |
| 2 | Application Insights<br>`foundry-fdyagenthandson-appinsights` | 監視メトリック発行者 | <span style='white-space:nowrap'>Azure Functions のマネージド ID</span><br>（サービス プリンシパル） | 実行の記録の送信 |

2 つのロールは、Azure Functions の作成の画面でマネージド ID を選択すると、自動で割り当てられる。

### 前提となるリソース プロバイダー

次のリソース プロバイダーが、サブスクリプションに登録済みであることを前提とする。Azure ポータルで Azure Functions を作成する場合、未登録のリソース プロバイダーは、通常、自動で登録される。

| リソース プロバイダー | 作成するリソース |
|---|---|
| `Microsoft.Web` | Azure Functions |
| `Microsoft.Storage` | ストレージ アカウント |
| `Microsoft.ManagedIdentity` | マネージド ID |

### ファイルの構成

Azure Functions にデプロイするコードは、`server` フォルダーに配置する。MCP サーバーを呼び出すスクリプトは、`server` の外に配置する。

```text
src/09-mcp-server/
├── server/                      Azure Functions にデプロイするコード
│   ├── function_app.py          ツールの実装（3 つの関数）
│   ├── host.json                MCP 拡張機能の読み込みと、MCP サーバーの名前と説明の設定
│   ├── local.settings.json      localhost で実行する場合の設定（言語、ストレージの接続先）
│   └── requirements.txt         Azure Functions に導入するパッケージ（azure-functions）
└── client.py                    MCP サーバーの呼び出し（localhost と Azure の両方に対応）
```

### MCP サーバーのコード

`function_app.py` は、3 つのツールを、それぞれ 1 つの関数で実装する。

```python
# src/09-mcp-server/server/function_app.py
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
    # ...（省略：申請を「承認待ち」の状態で追加し、Blob に保存する）

# 3. 申請の承認
@app.mcp_tool()
@app.mcp_tool_property(arg_name="number", description="承認する申請の番号")
@app.blob_input(arg_name="blob", **BLOB)
@app.blob_output(arg_name="output", **BLOB)
def approve_request(blob: func.InputStream, output: func.Out[str], number: int) -> str:
    """購入申請を承認し、状態を「承認済み」に変更する。"""
    # ...（省略：指定した番号の申請の状態を変更し、Blob に保存する）
```

申請の保存には、Azure Functions の Blob バインドを利用する。`@app.blob_input` と `@app.blob_output` を付けると、Blob の読み取りと書き込みを、Azure Functions が実行する。接続先の `AzureWebJobsStorage` は、localhost では Azurite、Azure ではストレージ アカウントである。

### MCP クライアントのコード

`client.py` は、MCP サーバーに接続し、ツールの一覧の取得と、ツールの呼び出しを順に実行する。エージェントを経由せずに、MCP サーバーの動作を確認する。

```python
# src/09-mcp-server/client.py
# ...（省略：import、エンドポイントの取得）

# Azure Functions の MCP サーバーは、既定で、キーをヘッダーに指定したリクエストのみを受け付ける
key = os.environ.get("MCP_SERVER_KEY", "").strip()
http = httpx2.AsyncClient(
    headers={"x-functions-key": key} if key else None,
    timeout=httpx2.Timeout(30, read=300),  # MCP の既定値：応答のストリームを、最大 300 秒待機する
    # Azure の MCP サーバーには OS のプロキシの設定を利用し、localhost には利用しない
    trust_env=endpoint != LOCALHOST,
)

# ...（省略：失敗した場合に表示する、ステータス コードの記録）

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

# ...（省略：実行と、失敗した場合の表示）
```

## 9.3 ハンズオン

- Azure Functions Core Tools をインストールする
- (テスト) localhost で MCP サーバーを実行する
- Azure Functions を作成する
- Azure Functions にコードをデプロイする
- (テスト) Azure の MCP サーバーを呼び出す
- Toolbox に MCP サーバーを追加する
  - キーの取得：Azure ポータルで、MCP サーバーの呼び出しに必要なキーをコピーする
  - ツールの追加：Foundry ポータルで、Toolbox `helpdesk-tools` に、キーベースのツール `purchase-mcp` を追加し、新しいバージョンを既定値に設定する
  - エージェントが利用する Toolbox のバージョンの切り替え：Foundry ポータルで、Prompt Agent `helpdesk-prompt` が利用する Toolbox を、新しいバージョンに切り替える
- (テスト) エージェントから MCP サーバーを呼び出す

### Azure Functions Core Tools をインストールする

1. Azure Functions Core Tools をインストールする（[MS Learn：Core Tools を使用してローカルで Azure Functions を開発する › Azure Functions Core Tools をインストールする](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-run-local?pivots=programming-language-python#install-the-azure-functions-core-tools)）

| OS | インストールの方法 |
|---|---|
| Windows | MS Learn の手順の［Windows］のタブから、インストーラー（MSI）をダウンロードして実行する |
| macOS | MS Learn の手順の［macOS］のタブのコマンドを実行する |
| Linux | MS Learn の手順の［Linux］のタブのコマンドを実行する |

2. VS Code を終了して開き直し、ターミナルでバージョンを確認する。インストールで追加された設定（PATH）を、ターミナルに反映するためである。MCP サーバーの実行には、4.0.7030 以降が必要である

```bash
func --version
```

3. VS Code の拡張機能［Azurite］（発行元：Microsoft）をインストールする。Azure Functions Core Tools での実行に必要な、ストレージのエミュレーターである（[MS Learn：Azurite エミュレーターをインストールして実行する › Azurite のインストール](https://learn.microsoft.com/ja-jp/azure/storage/common/storage-install-azurite#install-azurite)）

### (テスト) localhost で MCP サーバーを実行する

1. VS Code のコマンド パレット（F1）で、［Azurite: Start］を実行する
2. ターミナルで仮想環境を有効にし、MCP サーバーを起動する

```bash
python -m pip install -r src/09-mcp-server/server/requirements.txt
cd src/09-mcp-server/server
func start
```

確認：MCP サーバーのエンドポイントと、3 つの関数が表示される。起動したままにする。

```text
MCP server endpoint: http://localhost:7071/runtime/webhooks/mcp

Functions:

        approve_request: mcpToolTrigger

        list_requests: mcpToolTrigger

        submit_request: mcpToolTrigger
```

3. 別のターミナルで仮想環境を有効にし、MCP サーバーを呼び出す

```bash
python src/09-mcp-server/client.py
```

確認：3 つのツールの一覧と、登録した申請が表示される。申請は Azurite に保存され、Azure には反映されない。

```text
<ツールの一覧>
approve_request：購入申請を承認し、状態を「承認済み」に変更する。
list_requests：登録済みの購入申請の一覧（番号、資産番号、金額、状態）を表示する。
submit_request：新しい購入申請を登録する。

<ツールの呼び出し>
submit_request：申請 1（PC-001）を登録しました。状態は「承認待ち」です。
list_requests：[{"番号": 1, "資産番号": "PC-001", "金額": 300000, "状態": "承認待ち"}]
```

4. 最初のターミナルで Ctrl + C を押し、MCP サーバーを停止する。`cd ../../..` を実行し、リポジトリのフォルダーに戻る

### Azure Functions を作成する

1. Azure ポータルの上部の検索ボックスに「関数アプリ」と入力し、［関数アプリ］を選択して、［作成］を選択する。Azure ポータルでは、Azure Functions のリソースを「関数アプリ」と表示する
2. ［フレックス従量課金］を選択し、［選択］を選択する

![09-01](images/ch9-01-plan-marked.png)
*［関数アプリの作成］の画面。フレックス従量課金を選択した状態*

3. ［基本］のタブで、次の値を入力する

| 項目 | 値 |
|---|---|
| リソース グループ | `rg-fdyagenthandson` |
| 関数アプリ名 | `func-fdyagenthandson` |
| リージョン | Japan East |
| ランタイム スタック、バージョン | Python 3.13 |
| インスタンス サイズ | 2048 MB（既定値） |

![09-02](images/ch9-02-basics-marked.png)
*［関数アプリの作成］の［基本］の画面。名前、リージョン、ランタイムを入力した状態*

4. ［Storage］のタブで、［ストレージ アカウント］の［新規作成］を選択し、`stfdyagenthandson` を入力する

![09-03](images/ch9-03-storage-marked.png)
*［関数アプリの作成］の［Storage］の画面。新しいストレージ アカウントを指定した状態*

5. ［監視］のタブで、［Application Insights］に `foundry-fdyagenthandson-appinsights` を選択する

![09-04](images/ch9-04-monitor-marked.png)
*［関数アプリの作成］の［監視］の画面。エージェントのトレースと同じ Application Insights を選択した状態*

6. ［認証］のタブで、3 つのリソースの［認証の種類］に［マネージド ID］を選択する。必要なロールは、新しく作成されるマネージド ID に、自動で割り当てられる

![09-05](images/ch9-05-identity-marked.png)
*［関数アプリの作成］の［認証］の画面。3 つのリソースの認証の種類に、マネージド ID を選択した状態*

7. ［確認および作成］のタブで内容を確認し、［作成］を選択する

確認：デプロイの完了後、関数アプリ `func-fdyagenthandson` の［概要］の［状態］に、［実行中］と表示される。

### Azure Functions にコードをデプロイする

ターミナルで、次のコマンドを実行する。2 分程度で完了する。

```bash
cd src/09-mcp-server/server
func azure functionapp publish func-fdyagenthandson
cd ../../..
```

確認：「The deployment was successful!」と、3 つの関数が表示される。Azure ポータルの関数アプリ `func-fdyagenthandson` の［概要］の［関数］にも、3 つの関数が表示される。

![09-06](images/ch9-06-functions-marked.png)
*関数アプリ func-fdyagenthandson の［概要］の画面。3 つの関数が表示された状態*

### (テスト) Azure の MCP サーバーを呼び出す

1. 関数アプリ `func-fdyagenthandson` の［概要］で、［既定のドメイン］の値を確認する
2. MCP サーバーのキー（`mcp_extension`）を環境変数に設定し、MCP サーバーを呼び出す。`client.py` の引数には、MCP のエンドポイントを指定する

Windows（PowerShell）の場合：

```powershell
$env:MCP_SERVER_KEY = az functionapp keys list --resource-group rg-fdyagenthandson --name func-fdyagenthandson --query systemKeys.mcp_extension --output tsv
python src/09-mcp-server/client.py https://<既定のドメイン>/runtime/webhooks/mcp
```

macOS、Linux、Windows（Git Bash）の場合：

```bash
export MCP_SERVER_KEY=$(az functionapp keys list --resource-group rg-fdyagenthandson --name func-fdyagenthandson --query systemKeys.mcp_extension --output tsv)
python src/09-mcp-server/client.py https://<既定のドメイン>/runtime/webhooks/mcp
```

確認：localhost と同じ、3 つのツールの一覧が表示される。申請は未登録のため、一覧のツール `list_requests` の結果は空（`[]`）である。

### Toolbox に MCP サーバーを追加する

**<キーの取得>**

Azure ポータルで、関数アプリ `func-fdyagenthandson` を開き、左のメニューの［関数］>［アプリ キー］を選択して、［システム キー］の `mcp_extension`（MCP サーバーのキー）の値をコピーする（[MS Learn：Azure Functions 上の MCP サーバーを Foundry Agent Service エージェントに接続する › 資格情報の取得](https://learn.microsoft.com/ja-jp/azure/azure-functions/functions-mcp-foundry-tools#get-credentials)）。

![09-07](images/ch9-07-app-keys-marked.png)
*関数アプリ func-fdyagenthandson の［アプリ キー］の画面。システム キーに mcp_extension が表示された状態*

**<ツールの追加>**

1. Foundry ポータルの左のメニューの［ツール］で Toolbox `helpdesk-tools` を開き、［追加］>［ツールの追加］を選択する

![09-08](images/ch9-08-add-tool-marked.png)
*Toolbox helpdesk-tools の画面。ツールの追加のメニューを開いた状態*

2. ［カスタム］のタブで、［モデル コンテキスト プロトコル (MCP)］を選択し、［作成］を選択する

![09-09](images/ch9-09-custom-mcp-marked.png)
*［ツールの選択］の［カスタム］の画面。モデル コンテキスト プロトコル (MCP) を選択した状態*

3. 次の値を入力し、［接続］を選択する

| 項目 | 値 |
|---|---|
| 名前 | `purchase-mcp` |
| リモート MCP サーバー エンドポイント | `https://<既定のドメイン>/runtime/webhooks/mcp` |
| 認証 | キーベース |
| 資格情報 | 名前：`x-functions-key`<br>値：`mcp_extension` のキー |

![09-10](images/ch9-10-mcp-key-marked.png)
*［モデル コンテキスト プロトコル ツールの追加］の画面。キーの値を入力する前の状態*

4. 追加したツール `purchase-mcp` の［⋮］>［構成］を選択し、承認の設定に［すべてのツールを常に自動承認する］を選択して、［適用］を選択する

![09-11](images/ch9-11-approval-marked.png)
*ツール purchase-mcp の構成の画面。自動承認を選択した状態*

> [!NOTE]
> **解説：ツールの承認と、利用者の権限**
>
> 承認の設定は、ツールを呼び出す前に、利用者に確認を求める機能である。確認の処理は、エージェントの実行環境や、エージェントを呼び出すアプリケーションが担当する（[MS Learn：ホストされているエージェントでツールボックスを使用する › ツールの承認を強制する](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval)）。利用者の権限の確認は含まないため、ツールの利用を利用者ごとに制御する場合は、MCP サーバーで権限を確認する。

5. 右上の［保存］を選択し、Toolbox の新しいバージョンを作成する
6. 上部のバージョンのメニューを開き、［既定値として設定］を選択する。保存のみでは、既定のバージョンは変わらない

![09-12](images/ch9-12-default-version-marked.png)
*Toolbox helpdesk-tools のバージョンのメニューを開いた画面。新しいバージョン（v2）を、既定値に設定する前の状態*

**<エージェントが利用する Toolbox のバージョンの切り替え>**

1. Prompt Agent `helpdesk-prompt` を開き、［ツール］の Toolbox `helpdesk-tools` の［⋮］>［バージョンの切り替え］を選択する

![09-13](images/ch9-13-switch-menu-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。Toolbox のメニューを開いた状態*

2. 作成した Toolbox のバージョン（番号が最も大きいバージョン）を選択し、［切り替え］を選択する

![09-14](images/ch9-14-switch-version-marked.png)
*［ツールボックスのバージョンを切り替える］の画面。新しいバージョン（バージョン 2）を選択した状態*

3. 右上の［保存］を選択する。Prompt Agent `helpdesk-prompt` の新しいバージョンが作成される

### (テスト) エージェントから MCP サーバーを呼び出す

1. Prompt Agent `helpdesk-prompt` のチャットで、次の依頼を送信する

```text
購入申請を登録してください。買い替える PC の資産番号は PC-004、金額は 350,000 円です。
```

![09-15](images/ch9-15-submit-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。申請の登録の結果が表示された状態*

2. 続けて、次の依頼を送信する

```text
申請 1 を承認し、購入申請の一覧を表示してください。
```

![09-16](images/ch9-16-approve-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。承認の結果と、申請の一覧が表示された状態*

確認：申請 1 の状態が「承認待ち」から「承認済み」に変わる。

3. ターミナルで、Hosted Agent に、一覧の表示を依頼する

```bash
python src/07-hosted-agent/invoke.py helpdesk-hosted "購入申請の一覧を表示してください。"
```

確認：MCP サーバーの一覧のツール `purchase-mcp___list_requests` が呼び出され、同じ一覧が表示される。Hosted Agent は、Toolbox の既定のバージョンを利用するため、コードの変更と再デプロイは不要である。

この構成では、エージェントを利用するすべてのユーザーが、申請の承認も実行可能である。MCP サーバーが受け取る情報は共通のキーのみであり、利用者の識別は不可のためである。

# 10. （オプション） MCP サーバーの利用者ごとの認証・認可

作成した MCP サーバーは、すべての利用者が共通のキーで呼び出すため、誰が呼び出したかを識別せず、申請の承認も、すべての利用者が実行可能である。認証に利用する情報を、共通のキーから、利用者本人のアクセス トークンに変更し、申請の承認を、承認を担当する利用者のみに許可する。

> [!WARNING]
> **注意：この章の操作に必要な Microsoft Entra ロール**
>
> この章の操作（アプリ登録の作成と設定、アプリ ロールの割り当て）は、Microsoft Entra ロールの「アプリケーション管理者」、または「クラウド アプリケーション管理者」を割り当てたユーザーで実施する（[MS Learn：アプリケーションへのユーザーとグループの割り当てを管理する › 前提条件](https://learn.microsoft.com/ja-jp/entra/identity/enterprise-apps/assign-user-or-group-access-portal#prerequisites)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 8, "nodeSpacing": 26, "rankSpacing": 40, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}, "themeCSS": "g.edgeLabel g.label[data-id=L_AG_TB_0] foreignObject{transform:translateX(22px)} g.node foreignObject{overflow:visible}"}}%%
flowchart LR
  PC["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>端末</b></div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>ブラウザー</b><br>Foundry ポータル<br>Azure ポータル</div><div style='text-align:left;white-space:nowrap;background:rgb(255,255,255);border:1px solid rgb(73,80,87);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:150px;'><b>VS Code</b><br>Python SDK</div></div>"]
  subgraph RG["<div style='width:1327px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>リソース グループ</b></div>"]
    AI["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Application Insights</b><br>エージェントのトレースを収集</div>"]
    LA["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>Log Analytics ワークスペース</b><br>トレースのデータを保存</div>"]
    subgraph FR["<div style='width:847px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry リソース</b></div>"]
      subgraph PJ["<div style='width:807px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>プロジェクト</b></div>"]
        AG["<div style='text-align:left;white-space:nowrap;padding:4px 6px 8px 6px'><div style='text-align:left;padding:0 2px 2px 2px'><b>エージェント</b></div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Prompt Agent</b><br>設定で作成したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装したエージェント</div><div style='text-align:left;white-space:nowrap;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:7px 12px;margin:8px 0 0 0;line-height:1.5;min-width:236px;'><b>Hosted Agent</b><br>コードで実装した Workflow</div></div>"]
        subgraph TB["<div style='width:338px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Toolbox</b></div>"]
          TKB["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px'><b>ナレッジ ベース（MCP）</b><br>社内の規則、MS Learn を検索</div>"]
          TCI["<div style='padding:0px 0 26px 0'><div style='box-sizing:border-box;width:280px;height:72px;text-align:left;white-space:nowrap;line-height:1.55;background:rgb(234,243,252);border:1px solid rgb(140,185,230);padding:12px 21px'><b>Code Interpreter</b><br>Python のコードを実行</div></div>"]
          TRQ["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:3px 6px;'><div><span><b>カスタム MCP ツール</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>購入申請の一覧、登録、承認</div>"]
        end
        SPB["<div style='width:1px;height:1px'></div>"]
      end
      subgraph WMD[" "]
        MD["<div style='text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px'><b>モデルのデプロイ</b><br>エージェント、ナレッジ ベースが利用</div>"]
      end
    end
    SRG@{ shape: anchor }
    FN["<div style='position:relative;text-align:left;white-space:nowrap;min-width:236px;line-height:1.55;padding:8px 14px;'><div><span><b>Azure Functions</b></span><span style='position:absolute;top:-2px;right:-8px;font-size:11px;line-height:16px;border:1px solid rgb(134,142,150);border-radius:9px;padding:0 8px;color:rgb(73,80,87);background:rgb(255,255,255)'>オプション</span></div>カスタム MCP サーバー（購入申請）</div>"]
    subgraph IQ["<div style='width:366px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Foundry IQ（Azure AI Search）</b></div>"]
      SIQ@{ shape: anchor }
      subgraph KB["<div style='width:326px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>ナレッジ ベース</b>　横断して検索</div>"]
        KS1["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>PC 購入ガイドライン（PDF）</div>"]
        KS2["<div style='text-align:left;white-space:nowrap;min-width:214px;line-height:1.55;padding:1px 6px'><b>ナレッジ ソース</b><br>MS Learn（MCP サーバー）</div>"]
      end
    end
  end
  X4@{ shape: anchor }
  LEARN["<div style='text-align:left;white-space:nowrap;min-width:216px;line-height:1.55;padding:8px 14px'><b>Microsoft Learn MCP Server</b><br>MS Learn の検索を提供</div>"]
  TKB --> KB
  AG -- "モデル" --> MD
  SPB ~~~ TCI
  KS2 --> LEARN
  PC --> AG
  SPB ~~~ TRQ
  AG -- "ツール" --> TB
  LA <--> AI
  TRQ --> FN
  SIQ ~~~ X4
  AG -- "トレース" --> AI
  SRG ~~~ MD
  classDef pc fill:#f8f9fa,stroke:#868e96
  classDef shared fill:#ffffff,stroke:#7fa0d0
  classDef grp fill:#ffffff,stroke:#9db7dd
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef ks fill:#ffffff,stroke:#2e7d32
  classDef tool fill:#eaf3fc,stroke:#8cb9e6
  classDef sp fill:none,stroke:none,opacity:0
  classDef sp0 fill:none,stroke:none
  class PC pc
  class LEARN pc
  class MD shared
  class AG grp
  class AI conn
  class LA conn
  class FN conn
  class TCI sp0
  class TKB tool
  class TRQ tool
  class KS1 ks
  class KS2 ks
  style FN stroke:#e03131,stroke-width:4px
  style TRQ stroke:#e03131,stroke-width:4px
  class SRG,SIQ,SPB,X4 sp
  style WMD fill:none,stroke:none
  style RG fill:#f8f9fa,stroke:#868e96
  style FR fill:#eef1f8,stroke:#0078d4
  style PJ fill:#ffffff,stroke:#5b9bd5
  style TB fill:#f8fbfe,stroke:#9db7dd
  style IQ fill:#f0f5ee,stroke:#2e7d32
  style KB fill:#ffffff,stroke:#2e7d32
  linkStyle 1 interpolate basis
  linkStyle 10 interpolate basis
  linkStyle 0 stroke:#343a40
  linkStyle 1 stroke:#343a40
  linkStyle 3 stroke:#343a40
  linkStyle 4 stroke:#343a40
  linkStyle 6 stroke:#343a40
  linkStyle 7 stroke:#343a40,marker-end:none
  linkStyle 8 stroke:#e03131,stroke-width:3px
  linkStyle 10 stroke:#343a40
```

- [10.1 基礎知識](#101-基礎知識)
  - [共有認証と個別認証](#共有認証と個別認証)
  - [ユーザー委任と OAuth ID パススルー](#ユーザー委任と-oauth-id-パススルー)
  - [アプリ ロール](#アプリ-ロール)
- [10.2 設計](#102-設計)
  - [全体の構成](#全体の構成-1)
  - [エージェントごとの Toolbox のバージョン](#エージェントごとの-toolbox-のバージョン)
  - [アプリ登録](#アプリ登録)
  - [アプリ ロールの割り当て](#アプリ-ロールの割り当て)
  - [認可のコード](#認可のコード)
- [10.3 ハンズオン](#103-ハンズオン)
  - [MCP サーバーをアプリ登録する（MCP 認証を有効にする）](#mcp-サーバーをアプリ登録するmcp-認証を有効にする)
  - [アプリ ロールを割り当てる](#アプリ-ロールを割り当てる)
  - [Azure Functions に認可のコードをデプロイする](#azure-functions-に認可のコードをデプロイする)
  - [クライアントをアプリ登録する](#クライアントをアプリ登録する)
  - [Toolbox の接続(Connection) を変更する](#toolbox-の接続connection-を変更する)
  - [(テスト) アプリ ロールを割り当てた利用者で呼び出す](#テスト-アプリ-ロールを割り当てた利用者で呼び出す)
  - [(テスト) アプリ ロールがない利用者で呼び出す](#テスト-アプリ-ロールがない利用者で呼び出す)
  - [(後処理) Toolbox の既定のバージョンを購入申請のツールの追加前に戻す](#後処理-toolbox-の既定のバージョンを購入申請のツールの追加前に戻す)

## 10.1 基礎知識

### 共有認証と個別認証

**接続(Connection) の認証は、すべての利用者が同じ ID で MCP サーバーの認証を受ける共有認証と、利用者ごとに本人の ID で認証を受ける個別認証に分かれる。ツールの利用を利用者ごとに制御する場合は、個別認証が必須である**（[MS Learn：モデル コンテキスト プロトコル (MCP) ツールの認証を設定する › 認証方法を選択する](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/mcp-authentication#choose-an-authentication-method)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 34, "rankSpacing": 64, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  L1["<div style='text-align:left;white-space:nowrap;min-width:290px;line-height:1.55'><b>共有認証</b><br>・キーベース<br>・Microsoft Entra（マネージド ID など）</div>"]
  L2["<div style='text-align:left;white-space:nowrap;min-width:290px;line-height:1.55'><b>個別認証</b><br>・ユーザー委任<br>・OAuth ID パススルー</div>"]
  U1["<div style='text-align:center;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>利用者 A、利用者 B</b></div>"]
  U2["<div style='text-align:center;white-space:nowrap;min-width:150px;line-height:1.55;padding:4px 8px'><b>利用者 A、利用者 B</b></div>"]
  A1["<div style='text-align:center;white-space:nowrap;min-width:110px;line-height:1.55;padding:4px 8px'><b>エージェント</b></div>"]
  A2["<div style='text-align:center;white-space:nowrap;min-width:110px;line-height:1.55;padding:4px 8px'><b>エージェント</b></div>"]
  S1["<div style='text-align:left;white-space:nowrap;min-width:270px;line-height:1.55;padding:4px 8px'><b>MCP サーバー</b><br>利用者の識別：<b>不可</b><br>すべての利用者に、同じ操作を許可</div>"]
  S2["<div style='text-align:left;white-space:nowrap;min-width:270px;line-height:1.55;padding:4px 8px'><b>MCP サーバー</b><br>利用者の識別：<b>可能</b><br>利用者ごとに、操作を許可</div>"]
  L1 ~~~ U1
  L2 ~~~ U2
  U1 --> A1
  U2 --> A2
  A1 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 10px;background:rgb(243,240,255);border:1px solid rgb(112,72,232)'><b>接続(Connection)</b><br>キー、またはサービス プリンシパルで認証</div>" --> S1
  A2 -- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 10px;background:rgb(243,240,255);border:1px solid rgb(112,72,232)'><b>接続(Connection)</b><br>利用者本人のユーザー プリンシパルで認証</div>" --> S2
  classDef box fill:#ffffff,stroke:#495057
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef gray fill:#f8f9fa,stroke:#868e96
  classDef none fill:none,stroke:none
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class L1,L2 none
  class U1,U2,A1,A2 box
  class S1,S2 yel
  linkStyle 2,3,4,5 stroke:#343a40
```

### ユーザー委任と OAuth ID パススルー

**個別認証には、ユーザー委任と OAuth ID パススルーの 2 つの方式がある。どちらの方式も、MCP サーバーに、利用者本人のアクセス トークンを渡す。異なる点は、MCP サーバー宛てのトークンの取得方法である**（[MS Learn：Microsoft Foundry のツールのユーザーの委任 › ユーザーの委任オプション](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/user-delegation#user-delegation-options)）。

| 方式 | 利用者のサインイン | MCP サーバー宛てのトークンの取得 | 利用する場面 |
|---|---|---|---|
| <span style='white-space:nowrap'><b>ユーザー委任</b><br>（On-Behalf-Of フロー）</span> | <span style='white-space:nowrap'>1 回<br>（エージェントの利用の際）</span> | <span style='white-space:nowrap'><b>1 回目のサインインのトークン</b>を、<br>Microsoft Entra ID で、<br>MCP サーバー宛てのトークンに交換する</span> | <span style='white-space:nowrap'><b>Microsoft のサービスの MCP サーバー</b><br>例：Fabric、Azure DevOps</span> |
| <span style='white-space:nowrap'><b>OAuth ID パススルー</b></span> | <span style='white-space:nowrap'>2 回<br>（エージェントの利用の際と、<br>接続(Connection) の最初の利用の際）</span> | <span style='white-space:nowrap'><b>2 回目のサインインで、<br>MCP サーバー宛てのトークンを取得</b>し、<br>接続(Connection) ごと、利用者ごとに保存する</span> | <span style='white-space:nowrap'><b>独自の MCP サーバー</b><br>Microsoft 以外のサービスの MCP サーバー</span> |

独自の MCP サーバーでのユーザー委任は、エージェント ID がトークンを交換する方式（プレビュー）で対応する。Foundry ポータルなどの開発用のクライアントからのエージェントの呼び出しでは、この方式は利用不可である（[MS Learn：Microsoft Foundry のツールのユーザーの委任 › アクターとしてのエージェント ID (プレビュー)](https://learn.microsoft.com/ja-jp/azure/foundry/agents/concepts/user-delegation#agent-identity-as-the-actor-preview)）。

次の 2 つの図の赤枠は、MCP サーバー宛てのトークンを取得する手順である。

**<ユーザー委任（On-Behalf-Of フロー）>**

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "block": {"padding": 0}}}%%
block-beta
    columns 15
    space:6 EN["<div style='width:270px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>Microsoft Entra ID</b></div>"]:3 space:6
    space:15
    space:15
    space:15
    space:15
    US["<div style='width:270px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>利用者</b></div>"]:3 space:3 AG["<div style='width:270px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>エージェント</b></div>"]:3 space:3 MS["<div style='width:270px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>MCP サーバー</b></div>"]:3
    US -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>1. サインイン</b></div>" --> EN
    US -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>2. エージェントの呼び出し</b><br>利用者のトークン<br>（Foundry 宛て）</div>" --> AG
    AG -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;border:2px solid rgb(224,49,49);background:rgb(255,255,255)'><b>3. トークンを交換</b><br>Foundry 宛て → MCP サーバー宛て</div>" --> EN
    EN --> AG
    AG -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>4. ツールの呼び出し</b><br>利用者のトークン<br>（MCP サーバー宛て）</div>" --> MS
    classDef box fill:#ffffff,stroke:#495057
    class EN,US,AG,MS box
```

**<OAuth ID パススルー>**

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "block": {"padding": 0}}}%%
block-beta
    columns 15
    space:6 EN["<div style='width:270px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>Microsoft Entra ID</b></div>"]:3 space:6
    space:15
    space:15
    space:15
    space:15
    US["<div style='width:270px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>利用者</b></div>"]:3 space:3 AG["<div style='width:270px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>エージェント</b></div>"]:3 space:3 MS["<div style='width:270px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>MCP サーバー</b></div>"]:3
    US -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>1. サインイン</b>（1 回目）<br><span style='display:inline-block;border:2px solid rgb(224,49,49);background:rgb(255,255,255);padding:0 6px;margin:3px 0 1px -8px'><b>3. サインイン</b>（2 回目）</span></div>" --> EN
    US -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>2. エージェントの呼び出し</b><br>利用者のトークン<br>（Foundry 宛て）</div>" --> AG
    EN -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;border:2px solid rgb(224,49,49);background:rgb(255,255,255)'><b>4. トークンを発行</b><br>MCP サーバー宛て<br>接続(Connection) ごとに保存</div>" --> AG
    AG -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>5. ツールの呼び出し</b><br>保存した、利用者のトークン<br>（MCP サーバー宛て）</div>" --> MS
    classDef box fill:#ffffff,stroke:#495057
    class EN,US,AG,MS box
```

**<サインインの依頼への対応>**

OAuth ID パススルーでは、利用者のトークンが未取得の場合に、エージェントの回答の代わりに、サインインの依頼（`oauth_consent_request`）が返却される。依頼には、サインインの画面の URL が含まれる（[MS Learn：モデル コンテキスト プロトコル (MCP) ツールの認証を設定する › OAuth ID パススルーを使用したフロー](https://learn.microsoft.com/ja-jp/azure/foundry/agents/how-to/mcp-authentication#flow-using-oauth-identity-passthrough)）。利用者が依頼を受け取るには、エージェントの呼び出し元に、依頼を返却する必要がある。

| エージェントの種類 | サインインの依頼の返却 |
|---|---|
| Prompt Agent | Foundry が、依頼を呼び出し元に返却する |
| Hosted Agent（エージェント） | エージェントを公開するサーバー（`ResponsesHostServer`）が、依頼を呼び出し元に返却する |
| Hosted Agent（Workflow） | 手順の中でエージェントを実行する場合は、依頼を呼び出し元に返却する処理を、コードで実装する必要がある。実装がない場合は、エラーで終了する |

### アプリ ロール

**ロールは、操作する対象ごとに種類が異なり、認可では、対象に対応するロールが確認される。独自に開発したアプリケーションの操作は、アプリ ロールで許可する**（[MS Learn：アプリケーションにアプリ ロールを追加してトークンで受け取る](https://learn.microsoft.com/ja-jp/entra/identity-platform/howto-add-app-roles-in-apps)）。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 30, "rankSpacing": 56, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "basis", "minNodeWidth": 0}}}%%
flowchart LR
  U["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>利用者</b><br>クライアントから、<br>アクセス トークンを送信</div>"]
  subgraph W3[" "]
  subgraph T3["<div style='width:1066px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>独自に開発したアプリケーション</b>　例：Azure Functions の MCP サーバー</div>"]
    A3["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>認証</b><br>トークンを検証<br><span style='font-size:13px;color:rgb(73,80,87)'>MCP 認証</span></div>"]
    Z3["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>認可</b><br>アプリ ロールを確認<br><span style='font-size:13px;color:rgb(73,80,87)'>関数のコード</span></div>"]
    P3["<div style='text-align:left;white-space:nowrap;min-width:340px;line-height:1.55;padding:4px 8px'><b>操作の実行</b><br>アプリケーションの操作（ツールの処理）</div>"]
  end
  end
  subgraph W2[" "]
  subgraph T2["<div style='width:1066px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Azure のリソース</b></div>"]
    A2["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>認証</b><br>トークンを検証</div>"]
    Z2["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>認可</b><br>Azure ロールを確認</div>"]
    P2["<div style='text-align:left;white-space:nowrap;min-width:340px;line-height:1.55;padding:4px 8px'><b>操作の実行</b><br>リソースの管理、データの操作</div>"]
  end
  end
  subgraph W1[" "]
  subgraph T1["<div style='width:1066px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>Microsoft Entra ID</b></div>"]
    A1["<div style='text-align:left;white-space:nowrap;min-width:170px;line-height:1.55;padding:4px 8px'><b>認証</b><br>トークンを検証</div>"]
    Z1["<div style='text-align:left;white-space:nowrap;min-width:230px;line-height:1.55;padding:4px 8px'><b>認可</b><br>Microsoft Entra ロールを確認</div>"]
    P1["<div style='text-align:left;white-space:nowrap;min-width:340px;line-height:1.55;padding:4px 8px'><b>操作の実行</b><br>ユーザー、グループ、アプリ登録の管理</div>"]
  end
  end
  U --> A3
  U --> A2
  U --> A1
  A3 --> Z3
  A2 --> Z2
  A1 --> Z1
  Z3 --> P3
  Z2 --> P2
  Z1 --> P1
  classDef box fill:#ffffff,stroke:#495057
  class U,A1,A2,A3,Z1,Z2,Z3,P1,P2,P3 box
  style T1 fill:#f8f9fa,stroke:#868e96
  style T2 fill:#f8f9fa,stroke:#868e96
  style T3 fill:#f8f9fa,stroke:#868e96
  style W1 fill:none,stroke:none
  style W2 fill:none,stroke:none
  style W3 fill:none,stroke:none
  style Z3 stroke:#e03131,stroke-width:3px
  linkStyle 0,1,2,3,4,5,6,7,8 stroke:#343a40
```

| ロール | 許可する操作 | ロールを定義する場所 | ロールを確認する場所 |
|---|---|---|---|
| Microsoft Entra ロール | ユーザー、グループ、アプリ登録などの管理 | Microsoft Entra ID | Microsoft Entra ID |
| Azure ロール | Azure のリソースの管理、データの操作 | Azure | Azure Resource Manager、Azure の各サービス |
| **アプリ ロール** | **独自に開発したアプリケーションの操作** | **アプリケーションのアプリ登録** | **アプリケーションのコード** |

**Azure Functions でホストする MCP サーバーの場合、Azure Functions の Azure ロールは、関数のデプロイや設定などの、リソースの管理を許可する。ツールの呼び出しは、アプリ ロールで許可する**。

**<アプリ登録>**

**アプリ ロールを利用するには、アプリケーション（リソース）と、アプリケーションを呼び出すクライアントを、Microsoft Entra ID のアプリ登録で登録する**（[MS Learn：アプリケーション モデル › アプリケーションを登録する](https://learn.microsoft.com/ja-jp/entra/identity-platform/application-model#register-an-application)）。アプリ ロールは、リソースのアプリ登録で定義し、利用者に割り当てる。割り当てたロールの値は、その利用者のアクセス トークンの `roles` に記載される。

| アプリ登録 | 表す対象 | 主な設定 |
|---|---|---|
| リソース | MCP サーバー（トークンの宛先） | ・アプリ ロール：利用者に割り当てるロールを定義する<br>・スコープ：クライアントが、トークンの宛先として指定する値である |
| クライアント | 接続(Connection)（トークンをリクエストする側） | ・クライアント シークレット：Microsoft Entra ID の認証を受けるための、資格情報である<br>・リダイレクト URI：サインインの結果を受け取る URL である |

**<実装例>**

Azure Functions の MCP サーバーでは、認証を MCP 認証が担当し、認可を関数のコードが担当する。MCP 認証が制御する範囲は、MCP サーバー全体へのアクセスであり、ツール単位の制御は、関数のコードで実装する（[MS Learn：組み込みの MCP サーバー承認を構成する (プレビュー)](https://learn.microsoft.com/ja-jp/azure/app-service/configure-authentication-mcp)）。

MCP 認証は、検証したトークンの記載を、リクエストの `X-MS-CLIENT-PRINCIPAL` ヘッダーに追加して、関数のコードに渡す。ヘッダーの値は、次の JSON を、Base64 でエンコードした文字列である（[MS Learn：Azure App Service 認証でユーザー ID を操作する › クライアント プリンシパル ヘッダーをデコードする](https://learn.microsoft.com/ja-jp/azure/app-service/configure-authentication-user-identities#decode-the-client-principal-header)）。

```json
// アクセス トークンの記載（クレーム）。MCP 認証が、X-MS-CLIENT-PRINCIPAL ヘッダーに追加する
{
  "claims": [
    { "typ": "name", "val": "利用者の名前" },
    { "typ": "roles", "val": "アプリ ロールの値" }
  ]
}
```

次のコードは、ヘッダーから利用者の名前とロールを取得し、利用者に応じた制御を、2 つの方法で実装する例である。

```python
# MCP サーバーの実装（Azure Functions）
import base64
import json

import azure.functions as func
from azure.functions.mcp import MCPToolContext

app = func.FunctionApp()

# 項目のデータ（例）。所有者は、利用者の名前
ITEMS = [{"名前": "項目 1", "所有者": "利用者 A"}, {"名前": "項目 2", "所有者": "利用者 B"}]

# 利用者の情報の取得：MCP 認証が追加したヘッダーをデコードし、利用者の名前とロールを取り出す
def get_caller(context: MCPToolContext) -> tuple[str, list[str]]:
    headers = context["transport"]["properties"]["headers"]
    principal = json.loads(base64.b64decode(headers["X-MS-CLIENT-PRINCIPAL"]))
    claims = [(claim["typ"], claim["val"]) for claim in principal["claims"]]
    name = next(value for type_, value in claims if type_ == "name")
    roles = [value for type_, value in claims if type_ == "roles"]
    return name, roles

# 実装例 1（操作の許可）：必要なロールがない利用者の場合は、処理を実行せずに終了する
@app.mcp_tool()
@app.mcp_tool_property(arg_name="name", description="削除する項目の名前")
def delete_item(context: MCPToolContext, name: str) -> str:
    """指定した項目を削除する。"""
    _, roles = get_caller(context)
    if "Items.Delete" not in roles:
        return "拒否しました。必要なロールがありません。"
    return f"{name} を削除しました。"

# 実装例 2（データの絞り込み）：利用者の名前をもとに、本人が所有する項目のみを返却する
@app.mcp_tool()
def list_my_items(context: MCPToolContext) -> str:
    """利用者本人が所有する項目の一覧を表示する。"""
    user, _ = get_caller(context)
    my_items = [item for item in ITEMS if item["所有者"] == user]
    return json.dumps(my_items, ensure_ascii=False)
```

## 10.2 設計

### 全体の構成

**接続(Connection) の認証を、共有認証のキーベースから、個別認証の OAuth ID パススルーに変更し、承認のツール `approve_request` を、アプリ ロール `Request.Approve`（表示名：承認者）を割り当てた利用者（課長、部長）のみに許可する**。PC 購入ガイドラインでは、200,000 円以下の購入は課長、200,000 円を超える購入は部長が承認する。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "block": {"padding": 0}}}%%
block-beta
    columns 20
    space:6 EN["<div style='width:640px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>Microsoft Entra ID</b><br>アプリ登録（クライアント）：<span style='font-size:13px;color:rgb(73,80,87)'>app-fdyagenthandson-foundry</span><br>アプリ登録（リソース）：<span style='font-size:13px;color:rgb(73,80,87)'>app-fdyagenthandson-mcp</span>、アプリ ロール <span style='font-size:13px;color:rgb(73,80,87)'>Request.Approve</span></div>"]:8 space:6
    space:20
    space:20
    US["<div style='width:240px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>利用者</b><br>承認者、ほかの社員</div>"]:3 space:1 AG["<div style='width:240px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>エージェント</b><br><span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-prompt</span><br>Toolbox：<span style='font-size:13px;color:rgb(73,80,87)'>helpdesk-tools</span></div>"]:3 space:1 CN["<div style='width:320px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>接続(Connection)</b><br>認証：OAuth ID パススルー<br>利用者のトークンを保存</div>"]:4 space:3 FN["<div style='width:400px;padding:10px 0;white-space:nowrap;text-align:center;line-height:1.5'><b>Azure Functions</b>（MCP サーバー）<br>MCP 認証：トークンを検証<br>approve_request：アプリ ロールを確認</div>"]:5
    US -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>サインイン</b>（2 回目）</div>" --> EN
    CN -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>アプリ登録</b>（クライアント）<br>利用者のトークンを取得</div>" --> EN
    EN --> CN
    FN -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><b>アプリ登録</b>（リソース）<br>アプリ ロールを定義</div>" --> EN
    US --> AG
    AG --> CN
    CN -- "<div style='text-align:left;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'>利用者のトークン</div>" --> FN
    classDef box fill:#ffffff,stroke:#495057
    classDef pr fill:#f3f0ff,stroke:#7048e8
    classDef yel fill:#fff9db,stroke:#e0b400
    class EN,US,AG box
    class CN pr
    class FN yel
```

| 区分 | 項目 | 変更前 | 変更後 |
|---|---|---|---|
| 認証 | **接続(Connection) の認証** | **キーベース（共有認証）** | **OAuth ID パススルー（個別認証）** |
| 認証 | MCP サーバーが確認する内容 | キーの一致 | 利用者本人のアクセス トークン（MCP 認証） |
| 認可 | `list_requests`（一覧） | すべての利用者 | 同左 |
| 認可 | `submit_request`（登録） | すべての利用者 | 同左 |
| 認可 | `approve_request`（承認） | すべての利用者 | アプリ ロール `Request.Approve` を割り当てた利用者のみ |

個別認証の方式は、OAuth ID パススルーを選択する。独自の MCP サーバーを、Foundry ポータルのエージェントから呼び出す構成に対応する方式である。

### エージェントごとの Toolbox のバージョン

**OAuth ID パススルーのツールは、Prompt Agent `helpdesk-prompt` のみで利用する。Hosted Agent と Workflow は、購入申請のツールを追加する前の、Toolbox のバージョンを利用する**。

| エージェント | Toolbox のバージョン | 購入申請のツール | サインインの依頼への対応 |
|---|---|---|---|
| `helpdesk-prompt`<br>（Prompt Agent） | 新しいバージョンを、エージェントの設定で指定 | 利用する | 対応（チャットの画面に依頼を表示） |
| `helpdesk-hosted`<br>（Hosted Agent） | 指定なし（既定のバージョン） | 利用しない | 対応（ターミナルにサインインの URL を表示） |
| `purchase-workflow`<br>（Workflow） | 指定なし（既定のバージョン） | 利用しない | **未対応**（依頼を返却する処理を実装していない） |

Toolbox は、サインインが必要なツールを 1 つでも含む場合、サインインが完了するまで、全体が利用不可になる。既定のバージョンに OAuth ID パススルーのツールを含めると、サインインの依頼に未対応の Workflow `purchase-workflow` は、ナレッジ ベースの検索も失敗し、エラーで終了する。このため、既定のバージョンは、購入申請のツールを追加する前のバージョンに戻す。

### アプリ登録

**MCP サーバーを表すリソースと、接続(Connection) を表すクライアントを、アプリ登録で登録する**。

| アプリ登録 | 表す対象 | 名前 | 作成の方法 | 設定 |
|---|---|---|---|---|
| リソース | MCP サーバー | <span style='white-space:nowrap'>`app-fdyagenthandson-mcp`</span> | <span style='white-space:nowrap'>Azure Functions の MCP 認証を<br>有効にする際に、自動で作成</span> | ・アプリ ロール `Request.Approve`（表示名：承認者）<br>・承認済みのクライアント（Foundry のアプリ登録 `app-fdyagenthandson-foundry`） |
| クライアント | <span style='white-space:nowrap'>接続(Connection)</span> | <span style='white-space:nowrap'>`app-fdyagenthandson-foundry`</span> | <span style='white-space:nowrap'>Microsoft Entra 管理センターで登録</span> | ・クライアント シークレット<br>・リダイレクト URI |

名前の先頭の `app-` は、アプリ登録であることを示す。末尾は、アプリ登録が表す対象を示し、`-mcp` は MCP サーバー、`-foundry` は Foundry の接続(Connection) である。

### アプリ ロールの割り当て

**リソースのアプリ登録に定義したアプリ ロール `Request.Approve`（表示名：承認者）を、承認を担当する社員のユーザー プリンシパルに割り当てる**。割り当ては、アプリ登録をもとにテナントに作成される、エンタープライズ アプリケーション（サービス プリンシパル）で実施する。割り当てた社員のアクセス トークンの `roles` に、`Request.Approve` が記載される。

```mermaid
%%{init: {"layout": "dagre", "look": "classic", "theme": "default", "flowchart": {"padding": 12, "nodeSpacing": 40, "rankSpacing": 150, "wrappingWidth": 700, "subGraphTitleMargin": {"top": 10, "bottom": 12}, "curve": "linear", "minNodeWidth": 0}}}%%
flowchart LR
  subgraph AP["<div style='width:560px;text-align:left;white-space:nowrap;padding-left:12px;font-size:15px;line-height:18px;position:relative;top:2px'><b>MCP サーバー</b>（エンタープライズ アプリケーション）　<span style='font-size:13px;color:rgb(73,80,87)'>app-fdyagenthandson-mcp</span></div>"]
    R1["<div style='text-align:left;white-space:nowrap;min-width:380px;line-height:1.55;padding:4px 8px'><b>Request.Approve</b>　アプリ ロール<br>表示名：承認者<br><span style='font-size:13px;color:rgb(73,80,87)'>approve_request の呼び出しを許可</span></div>"]
  end
  U["<div style='text-align:left;white-space:nowrap;min-width:250px;line-height:1.55;padding:4px 8px'><b>承認を担当する社員</b><br>ユーザー プリンシパル</div>"]
  U <-- "<div style='text-align:center;white-space:nowrap;line-height:1.45;padding:2px 8px;background:rgb(236,236,237)'><span style='display:inline-block;min-width:22px;height:22px;line-height:22px;border-radius:11px;background:rgb(52,58,64);color:white;text-align:center;font-weight:bold;margin-right:8px'>1</span>割り当て</div>" --> R1
  classDef box fill:#ffffff,stroke:#495057
  classDef blue fill:#e7f5ff,stroke:#1971c2
  classDef yel fill:#fff9db,stroke:#e0b400
  classDef grn fill:#ebfbee,stroke:#2f9e44
  classDef gray fill:#f1f3f5,stroke:#868e96
  classDef org fill:#fff4e6,stroke:#e8590c
  classDef none fill:none,stroke:none
  classDef fr fill:#ffffff,stroke:#a9bfe3
  classDef conn fill:#f0f5ee,stroke:#2e7d32
  classDef proj fill:#ffffff,stroke:#5b9bd5
  classDef pr fill:#f3f0ff,stroke:#7048e8
  class R1 box
  style AP fill:#fff9db,stroke:#e0b400
  class U pr
  linkStyle 0 stroke:#343a40,marker-end:none
```

| # | スコープ<br>（ロールを定義するアプリケーション） | ロール | セキュリティ プリンシパル<br>（割り当て先） | 用途 |
|---|---|---|---|---|
| 1 | MCP サーバーのエンタープライズ アプリケーション<br>`app-fdyagenthandson-mcp` | `Request.Approve`<br>（アプリ ロール。表示名：承認者） | 承認を担当する社員<br>（ユーザー プリンシパル） | 承認のツール `approve_request` の呼び出し |

### 認可のコード

`src/10-mcp-authorization/server/function_app.py` は、`src/09-mcp-server/server/function_app.py` に、利用者の情報の取得と、承認者のロールの確認を追加した内容である。ほかのファイルは、同じ内容である。

```python
# src/10-mcp-authorization/server/function_app.py
# ...（省略：import、申請の保存先）

# 承認に必要なアプリ ロール（Microsoft Entra ID のアプリ登録で定義した値）
APPROVER_ROLE = "Request.Approve"

# 追加 1：利用者の情報の取得。MCP 認証は、検証したトークンの情報を、X-MS-CLIENT-PRINCIPAL ヘッダーに追加する
def get_caller(context: MCPToolContext) -> tuple[str, list[str]]:
    """App Service 認証が検証したトークンから、利用者の名前とアプリ ロールを取得する"""
    headers = context["transport"]["properties"]["headers"]
    principal = json.loads(base64.b64decode(headers["X-MS-CLIENT-PRINCIPAL"]))
    claims = [(claim["typ"], claim["val"]) for claim in principal["claims"]]
    name = next(value for type_, value in claims if type_ == "name")
    roles = [value for type_, value in claims if type_ == "roles"]
    return name, roles

# ...（省略：list_requests、submit_request は、変更なし）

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
    # ...（省略：指定した番号の申請の状態と、承認者の名前を、Blob に保存する）
```

## 10.3 ハンズオン

- MCP サーバーをアプリ登録する（MCP 認証を有効にする）
  - Azure ポータルで MCP 認証を有効にし、MCP サーバーのアプリ登録 `app-fdyagenthandson-mcp` を作成する
  - キーによる呼び出しが拒否されることを確認する
- アプリ ロールを割り当てる
  - アプリ ロールの作成：Microsoft Entra 管理センターで、MCP サーバーのアプリ登録 `app-fdyagenthandson-mcp` に、承認者のアプリ ロール `Request.Approve` を作成する
  - アプリ ロールの割り当て：Microsoft Entra 管理センターで、承認を担当するユーザーに、アプリ ロール `Request.Approve` を割り当てる
- Azure Functions に認可のコードをデプロイする
  - ターミナルで、デプロイ済みのコードを、アプリ ロール `Request.Approve` を割り当てた利用者のみに承認を許可するコードに更新する
- クライアントをアプリ登録する
  - アプリ登録の作成：Microsoft Entra 管理センターで、クライアント（Foundry）のアプリ登録 `app-fdyagenthandson-foundry` と、クライアント シークレットを作成する
  - 利用者の同意の省略：Microsoft Entra 管理センターで、MCP サーバーのアプリ登録 `app-fdyagenthandson-mcp` の承認済みのクライアントに、Foundry のアプリ登録 `app-fdyagenthandson-foundry` を追加する
  - MCP サーバーを呼び出すクライアントの許可：Azure ポータルで、MCP 認証の許可されたクライアントに、Foundry のアプリ登録 `app-fdyagenthandson-foundry` を追加する
- Toolbox の接続(Connection) を変更する
  - ツールの追加：Foundry ポータルで、Toolbox `helpdesk-tools` から、キーベースのツール `purchase-mcp` を削除し、OAuth ID パススルーのツール `purchase-mcp-oauth` を追加する
  - リダイレクト URI の登録：Microsoft Entra 管理センターで、クライアント（Foundry）のアプリ登録 `app-fdyagenthandson-foundry` に、ツールの追加の際に表示された URL を登録する
  - Toolbox の新しいバージョンの作成：Foundry ポータルで、ツールの自動承認を設定し、Toolbox の変更を保存する
  - エージェントが利用する Toolbox のバージョンの切り替え：Foundry ポータルで、Prompt Agent `helpdesk-prompt` が利用する Toolbox を、新しいバージョンに切り替える
- (テスト) アプリ ロールを割り当てた利用者で呼び出す
  - 承認者がサインインし、申請の登録と承認の両方に成功することを確認する
- (テスト) アプリ ロールがない利用者で呼び出す
  - ほかの社員がサインインし、申請の登録に成功し、承認が拒否されることを確認する
- (後処理) Toolbox の既定のバージョンを購入申請のツールの追加前に戻す
  - Foundry ポータルで、Hosted Agent と Workflow が利用するバージョンを変更し、両方が動作する状態に戻す

### MCP サーバーをアプリ登録する（MCP 認証を有効にする）

Azure Functions の MCP 認証を有効にし、MCP サーバーを表すリソースのアプリ登録を作成する。MCP サーバーの認証は、キーの確認から、アクセス トークンの検証に変わる。

1. Azure ポータルで、関数アプリ `func-fdyagenthandson` を開き、左のメニューの［AI］を選択して、［MCP 認証を有効にする］を選択する

![10-01](images/ch10-01-mcp-auth-marked.png)
*関数アプリ func-fdyagenthandson の［AI］の画面。MCP 認証を有効にする前の状態*

2. ［アプリの登録］が［新規作成］であることを確認し、［アプリ登録名］に `app-fdyagenthandson-mcp` を入力して、［保存］を選択する

![10-02](images/ch10-02-enable-auth-marked.png)
*関数アプリ func-fdyagenthandson の［MCP 認証を有効にする］の画面。アプリ登録名を入力した状態*

確認：［認証］に［オン］と表示される。MCP サーバーのアプリ登録 `app-fdyagenthandson-mcp` が作成され、キーによる MCP サーバーの呼び出しは無効になる。

3. キーを環境変数に設定したターミナルで、MCP サーバーを再度呼び出す

```bash
python src/09-mcp-server/client.py https://<既定のドメイン>/runtime/webhooks/mcp
```

確認：キーを指定した呼び出しも、401 で拒否される。以降は、アクセス トークンを追加した呼び出しのみを受け付ける。

### アプリ ロールを割り当てる

MCP サーバーのアプリ登録 `app-fdyagenthandson-mcp` に、アプリ ロール `Request.Approve`（表示名：承認者）を作成し、承認を担当するユーザーに割り当てる。

**<アプリ ロールの作成>**

1. ブラウザーで [Microsoft Entra 管理センター](https://entra.microsoft.com) を開き、［アプリの登録］の［すべてのアプリケーション］で、MCP サーバーのアプリ登録 `app-fdyagenthandson-mcp` を選択する

![10-03](images/ch10-03-app-registrations-marked.png)
*Microsoft Entra 管理センターの［アプリの登録］の画面。［すべてのアプリケーション］に、MCP サーバーのアプリ登録 app-fdyagenthandson-mcp が表示された状態*

2. ［アプリ ロール］>［アプリ ロールの作成］を選択し、次の値を入力して、［適用］を選択する

| 項目 | 値 |
|---|---|
| 表示名 | 承認者 |
| 許可されたメンバーの種類 | ユーザーまたはグループ |
| 値 | `Request.Approve` |
| 説明 | 購入申請を承認するツール（approve_request）を利用可能にする |

![10-04](images/ch10-04-app-role-marked.png)
*MCP サーバーのアプリ登録 app-fdyagenthandson-mcp の［作成 アプリ ロール］の画面。値を入力した状態*

**<アプリ ロールの割り当て>**

1. 同じアプリ登録の［概要］で、［サービス プリンシパルの作成］を選択する。ロールの割り当て先を管理する、エンタープライズ アプリケーションが作成される

![10-05](images/ch10-05-service-principal-marked.png)
*MCP サーバーのアプリ登録 app-fdyagenthandson-mcp の［概要］の画面。サービス プリンシパルを作成する前の状態*

2. 左のメニューの［エンタープライズ アプリ］で、MCP サーバーのエンタープライズ アプリケーション `app-fdyagenthandson-mcp` を開き、［ユーザーとグループ］>［ユーザーまたはグループの追加］を選択する

![10-06](images/ch10-06-users-and-groups-marked.png)
*MCP サーバーのエンタープライズ アプリケーション app-fdyagenthandson-mcp の［ユーザーとグループ］の画面。一覧に、割り当て済みのユーザーが表示された状態*

3. ［割り当ての追加］の［ユーザーとグループ］を選択する。承認を担当するユーザーを選択し、［選択］を選択する

![10-07](images/ch10-07-select-user-marked.png)
*［ユーザーとグループ］の画面。承認を担当するユーザーを選択した状態*

4. ロールに［承認者］が表示されていることを確認し、［割り当て］を選択する

![10-08](images/ch10-08-assign-role-marked.png)
*［割り当ての追加］の画面。ユーザーと、アプリ ロールの承認者を指定した状態*

確認：［ユーザーとグループ］に、割り当てたユーザーが表示される。アプリ ロールは、割り当ての後に発行されるトークンから反映される。

### Azure Functions に認可のコードをデプロイする

デプロイ済みの MCP サーバーのコードを、承認のツール `approve_request` で利用者のアプリ ロールを確認するコードに更新する。更新後のコードは、MCP 認証が追加する利用者の情報と、アプリ ロールの値 `Request.Approve` を参照する。ターミナルで、次のコマンドを実行する。

```bash
cd src/10-mcp-authorization/server
func azure functionapp publish func-fdyagenthandson
cd ../../..
```

確認：「The deployment was successful!」と表示される。

### クライアントをアプリ登録する

MCP サーバーを呼び出すクライアントである、Foundry の接続(Connection) を、アプリ登録 `app-fdyagenthandson-foundry` として登録し、MCP サーバーの利用を許可する。

**<アプリ登録の作成>**

1. [Microsoft Entra 管理センター](https://entra.microsoft.com) の［アプリの登録］で、［新規登録］を選択する

![10-09](images/ch10-09-new-registration-marked.png)
*Microsoft Entra 管理センターの［アプリの登録］の画面。［新規登録］を選択する前の状態*

2. ［名前］に `app-fdyagenthandson-foundry` を入力し、［サポートされているアカウントの種類］に［シングル テナントのみ］を選択して、［登録］を選択する

![10-10](images/ch10-10-register-client-marked.png)
*［アプリケーションの登録］の画面。名前とアカウントの種類を設定した状態*

3. ［概要］の［アプリケーション (クライアント) ID］と［ディレクトリ (テナント) ID］の値を控える

![10-11](images/ch10-11-client-ids-marked.png)
*クライアント（Foundry）のアプリ登録 app-fdyagenthandson-foundry の［概要］の画面。クライアント ID とテナント ID の位置*

4. ［証明書とシークレット］>［新しいクライアント シークレット］を選択する。［説明］に `foundry-connection` を入力し、［追加］を選択する

![10-12](images/ch10-12-client-secret-marked.png)
*クライアント（Foundry）のアプリ登録 app-fdyagenthandson-foundry の［証明書とシークレット］の画面。クライアント シークレットの説明を入力した状態*

5. 作成したクライアント シークレット `foundry-connection` の［値］をコピーし、控える。値の全体が表示されるのは、作成の直後のみである

![10-13](images/ch10-13-secret-value-marked.png)
*クライアント（Foundry）のアプリ登録 app-fdyagenthandson-foundry の［証明書とシークレット］の画面。作成したクライアント シークレットの［値］の位置*

**<利用者の同意の省略>**

MCP サーバーのアプリ登録 `app-fdyagenthandson-mcp` に、承認済みのクライアントとして、クライアント（Foundry）のアプリ登録 `app-fdyagenthandson-foundry` を追加する。承認済みのクライアントから MCP サーバーを利用する場合は、利用者による同意の操作が省略される（[MS Learn：組み込みの MCP サーバー承認を構成する (プレビュー) › Entra ID の同意の作成](https://learn.microsoft.com/ja-jp/azure/app-service/configure-authentication-mcp#entra-id-consent-authoring)）。

1. ［アプリの登録］で、MCP サーバーのアプリ登録 `app-fdyagenthandson-mcp` を開き、［API の公開］>［クライアント アプリケーションの追加］を選択する
2. クライアント（Foundry）のアプリ登録 `app-fdyagenthandson-foundry` のクライアント ID を入力し、スコープ `user_impersonation` を選択して、［アプリケーションの追加］を選択する

![10-14](images/ch10-14-authorize-client-marked.png)
*MCP サーバーのアプリ登録 app-fdyagenthandson-mcp の［API の公開］の画面。追加するクライアント ID を入力し、スコープを選択した状態*

**<MCP サーバーを呼び出すクライアントの許可>**

Azure Functions の MCP 認証に、許可されたクライアントとして、クライアント（Foundry）のアプリ登録 `app-fdyagenthandson-foundry` を追加する。MCP 認証を有効にした時点では、VS Code のみが許可されている。

1. Azure ポータルで、関数アプリ `func-fdyagenthandson` の［設定］>［認証］を選択し、ID プロバイダーの［編集］を選択する

![10-15](images/ch10-15-edit-provider-marked.png)
*関数アプリ func-fdyagenthandson の［認証］の画面。ID プロバイダーに、MCP サーバーのアプリ登録 app-fdyagenthandson-mcp が表示された状態*

2. ［許可されたクライアント アプリケーション］の編集の記号を選択する。クライアント（Foundry）のアプリ登録 `app-fdyagenthandson-foundry` のクライアント ID を追加し、［OK］を選択する

![10-16](images/ch10-16-allowed-client-marked.png)
*［ID プロバイダーの編集］の画面。1 行目の VS Code に続けて、2 行目にクライアント ID を追加した状態*

3. ［ID プロバイダーの編集］の［保存］を選択する

### Toolbox の接続(Connection) を変更する

Toolbox の接続(Connection) の認証を、キーベースから、OAuth ID パススルーに変更する。キーベースの接続(Connection) を利用するツールを削除し、OAuth ID パススルーのツールを追加する。

**<ツールの追加>**

1. Foundry ポータルの左のメニューの［ツール］で Toolbox `helpdesk-tools` を開き、キーベースのツール `purchase-mcp` の［⋮］>［削除］を選択する
2. ［追加］>［ツールの追加］を選択する

![10-17](images/ch10-17-delete-tool-marked.png)
*Toolbox helpdesk-tools の画面。ツール purchase-mcp のメニューを開いた状態*

3. ［カスタム］のタブで、［モデル コンテキスト プロトコル (MCP)］を選択し、［作成］を選択する

![10-18](images/ch10-18-custom-mcp-marked.png)
*［ツールの選択］の［カスタム］の画面。モデル コンテキスト プロトコル (MCP) を選択した状態*

4. 次の値を入力し、［接続］を選択する

| 項目 | 値 |
|---|---|
| 名前 | `purchase-mcp-oauth` |
| リモート MCP サーバー エンドポイント | キーベースのツール `purchase-mcp` と同じエンドポイント |
| 認証 | OAuth ID パススルー |
| クライアント ID、クライアント シークレット | クライアント（Foundry）のアプリ登録 `app-fdyagenthandson-foundry` の値 |
| トークン URL、URL の更新 | `https://login.microsoftonline.com/<テナント ID>/oauth2/v2.0/token` |
| 認証 URL | `https://login.microsoftonline.com/<テナント ID>/oauth2/v2.0/authorize` |
| スコープ | `api://<MCP サーバーのアプリ登録のクライアント ID>/user_impersonation offline_access`<br>（MCP サーバーのアプリ登録：`app-fdyagenthandson-mcp`） |

![10-19](images/ch10-19-oauth-connection-marked.png)
*［モデル コンテキスト プロトコル ツールの追加］の画面。クライアント シークレットを入力する前の状態*

5. 表示された［リダイレクト URL］をコピーし、［閉じる］を選択する

![10-20](images/ch10-20-redirect-url-marked.png)
*［資格情報プロバイダーが作成されました］の画面。リダイレクト URL が表示された状態*

**<リダイレクト URI の登録>**

Microsoft Entra 管理センターの［アプリの登録］で、クライアント（Foundry）のアプリ登録 `app-fdyagenthandson-foundry` を開き、［Authentication］>［リダイレクト URI の追加］>［Web］を選択する。コピーした URL を入力し、［構成］を選択する。

![10-21](images/ch10-21-redirect-uri-marked.png)
*クライアント（Foundry）のアプリ登録 app-fdyagenthandson-foundry の［Authentication］の画面。コピーした URL を入力した状態*

**<Toolbox の新しいバージョンの作成>**

1. Foundry ポータルの Toolbox `helpdesk-tools` で、OAuth ID パススルーのツール `purchase-mcp-oauth` の［⋮］>［構成］を選択する。承認の設定に［すべてのツールを常に自動承認する］を選択し、［適用］を選択する。ツールを呼び出す前の、実行の確認を省略する設定である。利用者のサインインは、この設定とは別に必要である

![10-22](images/ch10-22-approval-marked.png)
*Toolbox helpdesk-tools の、ツール purchase-mcp-oauth の構成の画面。自動承認を選択した状態*

2. 右上の［保存］を選択し、Toolbox の新しいバージョンを作成する

**<エージェントが利用する Toolbox のバージョンの切り替え>**

1. Prompt Agent `helpdesk-prompt` を開き、［ツール］の Toolbox `helpdesk-tools` の［⋮］>［バージョンの切り替え］を選択する

![10-23](images/ch10-23-switch-menu-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。Toolbox のメニューを開いた状態*

2. 作成した Toolbox のバージョン（番号が最も大きいバージョン）を選択し、［切り替え］を選択する

![10-24](images/ch10-24-switch-version-marked.png)
*［ツールボックスのバージョンを切り替える］の画面。新しいバージョン（バージョン 3）を選択した状態*

3. 右上の［保存］を選択する。Prompt Agent `helpdesk-prompt` の新しいバージョンが作成される

### (テスト) アプリ ロールを割り当てた利用者で呼び出す

アプリ ロール `Request.Approve` を割り当てたユーザー（承認者）が、申請の登録と承認を実行する。

1. 承認者が、Prompt Agent `helpdesk-prompt` のチャットで、次の依頼を送信する

```text
購入申請を登録してください。買い替える PC の資産番号は PC-009、金額は 200,000 円です。
```

2. サインインの依頼が表示される。接続(Connection) の最初の利用の際に必要な、2 回目のサインインである。［同意を開きます］を選択し、承認者のアカウントでサインインする。依頼が再度表示された場合は、同じ操作を繰り返す。サインインが完了すると、申請 2 が登録される

![10-25](images/ch10-25-consent-marked.png)
*Prompt Agent helpdesk-prompt のプレイグラウンドの画面。サインインの依頼が表示された状態*

3. 続けて、承認を依頼する。申請の番号が異なる場合は、登録の結果に表示された番号を指定する。申請 2 の承認に成功する

```text
申請 2 を承認してください。
```

確認：登録と承認の両方に成功する。承認者のアクセス トークンには、アプリ ロール `Request.Approve` が記載されているためである。

### (テスト) アプリ ロールがない利用者で呼び出す

アプリ ロールを割り当てていないユーザー（ほかの社員）が、同じ操作を実行する。ほかの社員にも、Foundry リソースの Foundry User を割り当てる。割り当ての反映には、数分を要する場合がある。

1. ほかの社員が、自身のアカウントで Prompt Agent `helpdesk-prompt` を開き、次の 2 つの依頼を順に送信する。最初の依頼で、同じ手順でサインインする

```text
購入申請を登録してください。買い替える PC の資産番号は PC-010、金額は 198,000 円です。
```

```text
申請 3 を承認してください。
```

![10-26](images/ch10-26-denied-marked.png)
*ほかの社員の、Prompt Agent helpdesk-prompt のプレイグラウンドの画面。承認が拒否された状態*

2. 承認者が、次の依頼を送信する

```text
申請 3 を承認し、購入申請の一覧を、承認者を含めて表示してください。
```

![10-27](images/ch10-27-approved-marked.png)
*承認者の、Prompt Agent helpdesk-prompt のプレイグラウンドの画面。承認の結果と、承認者の名前を含む一覧が表示された状態*

確認：次の結果になる。

| 利用者 | 依頼 | 結果 |
|---|---|---|
| 承認者 | 登録、承認、一覧 | すべて成功し、承認者の名前が記録される |
| ほかの社員 | 登録、一覧 | 成功する |
| ほかの社員 | 承認 | アプリ ロール `Request.Approve` がないため、関数のコードが拒否する |

同じエージェントと同じツールでも、MCP サーバーが、利用者本人のアクセス トークンのアプリ ロールを確認するため、利用者に応じて結果が変わる。申請 1 は、利用者を識別しない構成で承認したため、承認者の名前は記録されていない。

### (後処理) Toolbox の既定のバージョンを購入申請のツールの追加前に戻す

Hosted Agent と Workflow は、バージョンを指定しないエンドポイント（`…/toolboxes/helpdesk-tools/mcp`）を呼び出すコードで実装しているため、Toolbox の既定のバージョンを利用する。購入申請のツールを追加する前のバージョンを既定値に設定し、Hosted Agent と Workflow が動作する状態に戻す。

| Toolbox のバージョン<br>（画面の例） | 購入申請のツール | 既定値に設定した場合の動作 |
|---|---|---|
| v3 | `purchase-mcp-oauth`（OAuth ID パススルー） | Workflow は動作しない。ナレッジ ベースの検索にも利用者のサインインが必要になり、Workflow は、サインインの依頼に未対応である |
| v2（現在の既定値） | `purchase-mcp`（キーベース） | Hosted Agent と Workflow の両方が動作しない。MCP サーバーがキーを受け付けないため、ナレッジ ベースの検索も利用不可になる |
| **v1（戻す先）** | なし | Hosted Agent と Workflow の両方が動作する |

1. 左のメニューの［ツール］で Toolbox `helpdesk-tools` を開き、上部のバージョンのメニューで、キーベースのツール `purchase-mcp` を追加する前のバージョン（画面の例では v1）を選択する
2. 再度バージョンのメニューを開き、［既定値として設定］を選択する

![10-28](images/ch10-28-default-version-marked.png)
*Toolbox helpdesk-tools のバージョンのメニューを開いた画面。v1 を既定値に設定した後の状態*
