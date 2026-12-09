# IT資産管理ツール

Djangoで構築した、IT資産の登録・検索・状態確認を行うWebアプリケーションです。資産情報の一覧表示、詳細確認、新規登録、編集、削除に対応しています。

## 主な機能

- IT資産の登録・詳細表示・編集・削除
- 資産名、IPアドレス、OSによるキーワード検索
- 資産種別・稼働状態による絞り込み
- 登録資産数、稼働中・停止中・メンテナンス中の件数表示
- ログイン必須の資産管理画面とDjango管理画面

資産には、資産名、種別、IPアドレス、OS、稼働状態、備考、登録日時、更新日時を記録します。種別は「サーバー」「PC」「ネットワーク機器」「その他」、状態は「稼働中」「停止中」「メンテナンス中」です。IPアドレス、OS、備考は省略できます。

## 技術構成

- Python 3.10以降
- Django 5.2.20
- SQLite
- Bootstrap 5.3.3（CDN経由）

## セットアップと起動

プロジェクトのルート（`manage.py` があるディレクトリ）で実行します。

### 1. 仮想環境の作成

```bash
python -m venv .venv
source .venv/bin/activate
```

Windowsの場合は、仮想環境を次のように有効化します。

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. 依存パッケージのインストール

```bash
python -m pip install -r requirements.txt
```

### 3. Djangoの秘密鍵を設定

設定ファイルは `DJANGO_SECRET_KEY` 環境変数を必須とします。開発用の秘密鍵を生成し、環境変数に設定してください。

```bash
export DJANGO_SECRET_KEY="$(python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())')"
```

Windows PowerShellの場合:

```powershell
$env:DJANGO_SECRET_KEY = python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 4. データベースの準備

```bash
python manage.py migrate
```

### 5. 管理ユーザーの作成

```bash
python manage.py createsuperuser
```

画面の案内に従ってユーザー名とパスワードを設定します。資産管理画面へはログインが必要です。

### 6. 開発サーバーの起動

```bash
python manage.py runserver
```

ブラウザーで以下を開きます。

- 資産管理画面: <http://127.0.0.1:8000/>
- ログイン画面: <http://127.0.0.1:8000/login/>
- Django管理画面: <http://127.0.0.1:8000/admin/>

## 画面とURL

| URL | 機能 |
| --- | --- |
| `/` | 資産一覧、集計、検索・絞り込み |
| `/create/` | 資産の新規登録 |
| `/<資産ID>/` | 資産の詳細 |
| `/<資産ID>/update/` | 資産の編集 |
| `/<資産ID>/delete/` | 資産の削除 |
| `/login/` | ログイン |
| `/logout/` | ログアウト |
| `/admin/` | Django管理画面 |

一覧の検索条件はGETパラメーター `keyword`（資産名・IPアドレス・OS）、`category`（種別）、`status`（稼働状態）で指定します。資産情報の編集・削除を含む資産管理画面は、ログイン済みユーザーのみ利用できます。

## テスト

```bash
python manage.py test assets
```

## ディレクトリ構成

```text
config/                 Djangoプロジェクト設定、ルートURL、WSGI/ASGI設定
assets/                 IT資産管理アプリ
  migrations/           データベースマイグレーション
  templates/assets/     画面テンプレート
manage.py               Django管理コマンド
requirements.txt        Python依存パッケージ
db.sqlite3              SQLiteデータベース（初回 migrate 時に作成）
```

## 本番環境での利用について

現在の設定は開発用です。`DEBUG` は有効で、`ALLOWED_HOSTS` は空です。本番環境へ配置する前に、Djangoのデプロイチェックリストに従って設定を見直してください。`DJANGO_SECRET_KEY` は安全に管理し、ソースコードや公開リポジトリへ登録しないでください。
