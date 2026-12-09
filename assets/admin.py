from django.contrib import admin
from .models import Asset


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):

    # 一覧画面に表示する項目
    list_display = (
        "id",
        "name",
        "category",
        "ip_address",
        "os",
        "status",
        "updated_at",
    )

    # 絞り込み機能
    list_filter = (
        "category",
        "status",
    )

    # 検索対象
    search_fields = (
        "name",
        "ip_address",
        "os",
    )

    # 並び順（更新日時の降順）
    ordering = ("-updated_at",)

    # 編集不可の項目
    readonly_fields = (
        "created_at",
        "updated_at",
    )
