from django.shortcuts import render, redirect, get_object_or_404
from .models import Asset
from .forms import AssetForm
from django.db.models import Q, Count
from django.contrib.auth.decorators import login_required
# 一覧表示

# 一覧表示・検索
@login_required
def asset_list(request):

    # 全資産を取得
    assets = Asset.objects.all()

    # GETパラメータの取得
    keyword = request.GET.get("keyword", "").strip()
    category = request.GET.get("category", "")
    status = request.GET.get("status", "")

    # キーワード検索
    if keyword:
        assets = assets.filter(
            Q(name__icontains=keyword)
            | Q(ip_address__icontains=keyword)
            | Q(os__icontains=keyword)
        )

    # 資産種別による絞り込み
    if category:
        assets = assets.filter(category=category)

    # 稼働状態による絞り込み
    if status:
        assets = assets.filter(status=status)

    # 更新日時の降順
    assets = assets.order_by("-updated_at")

    # ダッシュボード用の全資産集計
    summary = Asset.objects.aggregate(
        total=Count("id"),
        running=Count(
            "id",
            filter=Q(status="running"),
        ),
        stopped=Count(
            "id",
            filter=Q(status="stopped"),
        ),
        maintenance=Count(
            "id",
            filter=Q(status="maintenance"),
        ),
    )

    context = {
        "assets": assets,
        "keyword": keyword,
        "category": category,
        "status": status,
        "category_choices": Asset.Category.choices,
        "status_choices": Asset.Status.choices,
        "result_count": assets.count(),
        "summary": summary,
    }

    return render(
        request,
        "assets/asset_list.html",
        context,
    )



# 新規登録
@login_required
def asset_create(request):
    if request.method == "POST":
        form = AssetForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("assets:asset_list")

    else:
        form = AssetForm()

    return render(
        request,
        "assets/asset_form.html",
        {
            "form": form,
            "title": "IT資産の新規登録",
        },
    )


# 詳細表示
@login_required
def asset_detail(request, pk):
    asset = get_object_or_404(Asset, pk=pk)

    return render(
        request,
        "assets/asset_detail.html",
        {"asset": asset},
    )


# 編集
@login_required
def asset_update(request, pk):
    asset = get_object_or_404(Asset, pk=pk)

    if request.method == "POST":
        form = AssetForm(request.POST, instance=asset)

        if form.is_valid():
            form.save()
            return redirect("assets:asset_list")

    else:
        form = AssetForm(instance=asset)

    return render(
        request,
        "assets/asset_form.html",
        {
            "form": form,
            "title": "IT資産の編集",
        },
    )


# 削除
@login_required
def asset_delete(request, pk):
    asset = get_object_or_404(Asset, pk=pk)

    if request.method == "POST":
        asset.delete()
        return redirect("assets:asset_list")

    return render(
        request,
        "assets/asset_confirm_delete.html",
        {"asset": asset},
    )
