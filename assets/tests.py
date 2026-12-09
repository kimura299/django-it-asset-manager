
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import Asset


class AssetTests(TestCase):

    # テストデータの準備
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="test_user",
            password="TestPassword123!",
        )

        self.asset = Asset.objects.create(
            name="Web Server",
            category="server",
            ip_address="10.0.1.10",
            os="Ubuntu 24.04",
            status="running",
            description="テスト用サーバー",
        )

        self.client.force_login(self.user)

    # 1. 未認証アクセス
    def test_login_required(self):
        self.client.logout()

        urls = [
            reverse("assets:asset_list"),
            reverse("assets:asset_create"),
            reverse("assets:asset_detail", args=[self.asset.pk]),
            reverse("assets:asset_update", args=[self.asset.pk]),
            reverse("assets:asset_delete", args=[self.asset.pk]),
        ]

        for url in urls:
            with self.subTest(url=url):
                response = self.client.get(url)

                self.assertRedirects(
                    response,
                    reverse("login") + "?next=" + url,
                )

    # 2. ログイン成功
    def test_login_success(self):
        self.client.logout()

        result = self.client.login(
            username="test_user",
            password="TestPassword123!",
        )

        self.assertTrue(result)

    # 3. ログイン失敗
    def test_login_failure(self):
        self.client.logout()

        result = self.client.login(
            username="test_user",
            password="wrong_password",
        )

        self.assertFalse(result)

    # 4. 資産一覧表示
    def test_asset_list(self):
        response = self.client.get(
            reverse("assets:asset_list")
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Web Server")

    # 5. 資産の新規登録
    def test_asset_create(self):
        response = self.client.post(
            reverse("assets:asset_create"),
            {
                "name": "DB Server",
                "category": "server",
                "ip_address": "10.0.2.10",
                "os": "Ubuntu 24.04",
                "status": "running",
                "description": "DBサーバー",
            },
        )

        self.assertRedirects(
            response,
            reverse("assets:asset_list"),
        )

        self.assertTrue(
            Asset.objects.filter(name="DB Server").exists()
        )

    # 6. 資産の詳細表示
    def test_asset_detail(self):
        response = self.client.get(
            reverse(
                "assets:asset_detail",
                args=[self.asset.pk],
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Web Server")

    # 7. 資産の編集
    def test_asset_update(self):
        response = self.client.post(
            reverse(
                "assets:asset_update",
                args=[self.asset.pk],
            ),
            {
                "name": "Updated Server",
                "category": "server",
                "ip_address": "10.0.1.10",
                "os": "Ubuntu 24.04",
                "status": "stopped",
                "description": "更新済み",
            },
        )

        self.assertRedirects(
            response,
            reverse("assets:asset_list"),
        )

        self.asset.refresh_from_db()

        self.assertEqual(
            self.asset.name,
            "Updated Server",
        )

        self.assertEqual(
            self.asset.status,
            "stopped",
        )

    # 8. 資産の削除
    def test_asset_delete(self):
        response = self.client.post(
            reverse(
                "assets:asset_delete",
                args=[self.asset.pk],
            )
        )

        self.assertRedirects(
            response,
            reverse("assets:asset_list"),
        )

        self.assertFalse(
            Asset.objects.filter(pk=self.asset.pk).exists()
        )

    # 9. 存在しない資産ID
    def test_asset_not_found(self):
        response = self.client.get(
            reverse(
                "assets:asset_detail",
                args=[99999],
            )
        )

        self.assertEqual(response.status_code, 404)

    # 10. キーワード検索
    def test_keyword_search(self):
        response = self.client.get(
            reverse("assets:asset_list"),
            {"keyword": "Web"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["result_count"], 1
        )

        response = self.client.get(
            reverse("assets:asset_list"),
            {"keyword": "NotFound"},
        )

        self.assertEqual(
            response.context["result_count"], 0
        )

    # 11. 稼働状態フィルター
    def test_status_filter(self):
        response = self.client.get(
            reverse("assets:asset_list"),
            {"status": "running"},
        )

        self.assertEqual(
            response.context["result_count"], 1
        )

        response = self.client.get(
            reverse("assets:asset_list"),
            {"status": "stopped"},
        )

        self.assertEqual(
            response.context["result_count"], 0
        )

    # 12. ダッシュボード集計
    def test_dashboard_summary(self):
        response = self.client.get(
            reverse("assets:asset_list"),
            {"status": "stopped"},
        )

        summary = response.context["summary"]

        self.assertEqual(summary["total"], 1)
        self.assertEqual(summary["running"], 1)
        self.assertEqual(summary["stopped"], 0)
        self.assertEqual(summary["maintenance"], 0)

        self.assertEqual(
            response.context["result_count"], 0
        )

    # 13. ログアウト
    def test_logout(self):
        response = self.client.post(
            reverse("logout")
        )

        self.assertRedirects(
            response,
            reverse("login"),
        )

        self.assertNotIn(
            "_auth_user_id",
            self.client.session,
        )
