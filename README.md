# SkillGraph Backend

AIを活用してスキルツリーや学習ロードマップを自動生成するバックエンドシステムです。

## 技術スタック
- **言語**: Python 3.13+
- **フレームワーク**: FastAPI
- **データベース**: SQLite (SQLAlchemy)
- **バリデーション**: Pydantic
- **アーキテクチャ**: Controller / Service / Repository パターン

## 動作フロー (Operational Flow)

以下は、ユーザーがロードマップを作成し、AIがスキルを生成するまでのシーケンス図です。

```mermaid
sequenceDiagram
    participant User as User
    participant API as User/Skill Controller
    participant Service as SkillService
    participant AI as AIService (Mock)
    participant Repo as Repositories
    participant DB as Database

    Note over User, DB: 1. ユーザー作成
    User->>API: POST /api/users/ (Create User)
    API->>Service: create_user()
    Service->>Repo: create()
    Repo->>DB: INSERT User
    DB-->>Repo: User Created
    Repo-->>Service: User Object
    Service-->>API: User Object
    API-->>User: 200 OK (User JSON)

    Note over User, DB: 2. ロードマップ作成とスキル生成
    User->>API: POST /api/skills/roadmaps/{user_id} (Target Goal)
    API->>Service: create_roadmap(goal)
    Service->>Repo: create(Roadmap)
    Repo->>DB: INSERT Roadmap
    
    Service->>AI: generate_steps(goal)
    Note right of AI: AIが目標に基づき<br>スキル/ステップを生成
    AI-->>Service: Steps List [Step1, Step2...]
    
    Service->>Repo: create(Skill - Root)
    Repo->>DB: INSERT Skill (Root)
    
    loop For each step
        Service->>Repo: create(Skill - Child)
        Repo->>DB: INSERT Skill (As Child of Root)
    end
    
    Service-->>API: Roadmap & Skills Created
    API-->>User: 200 OK (Roadmap JSON)
```

## セットアップと実行

### 前提条件
- Python 3.10以上

### インストール
```bash
# プロジェクトルートへ移動
cd backend

# 依存関係のインストール
pip install -r requirements.txt
```

### 実行
```bash
# サーバー起動 (ホットリロード有効)
uvicorn app.main:app --reload
```
サーバーが起動すると `http://localhost:8000` でアクセス可能です。

### API ドキュメント
ブラウザで以下のURLにアクセスすると、Swagger UIでAPIをテストできます。
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## ディレクトリ構成
```
backend/
 ├── app/
 │   ├── controllers/   # APIエンドポイント
 │   ├── services/      # ビジネスロジック
 │   ├── repositories/  # DBアクセス層
 │   ├── models/        # DBモデル
 │   ├── schemas/       # Pydanticスキーマ
 │   └── core/          # 設定関連
 ├── tests/             # テストコード
 └── requirements.txt   # 依存ライブラリ
```
