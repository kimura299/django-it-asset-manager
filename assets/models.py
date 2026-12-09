
from django.db import models


class Asset(models.Model):

    # 資産種別
    class Category(models.TextChoices):
        SERVER = "server", "サーバー"
        PC = "pc", "PC"
        NETWORK = "network", "ネットワーク機器"
        OTHER = "other", "その他"

    # 稼働状態
    class Status(models.TextChoices):
        RUNNING = "running", "稼働中"
        STOPPED = "stopped", "停止中"
        MAINTENANCE = "maintenance", "メンテナンス中"

    # 資産名
    name = models.CharField(max_length=100)

    # 資産種別
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
    )

    # IPアドレス
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
    )

    # OS
    os = models.CharField(
        max_length=100,
        blank=True,
    )

    # 稼働状態
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.STOPPED,
    )

    # 備考
    description = models.TextField(blank=True)

    # 登録日時
    created_at = models.DateTimeField(auto_now_add=True)

    # 更新日時
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
