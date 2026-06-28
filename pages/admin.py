from django.contrib import admin
from django.utils.html import format_html
# ✅ YoutubeVideo 모델 확인
from .models import MainBanner, PickupCharacter, Coupon, CouponReward, DownloadLink, Update, YoutubeVideo

# =========================
# 1. 메인 배너
# =========================
@admin.register(MainBanner)
class MainBannerAdmin(admin.ModelAdmin):
    list_display = ("id", "preview", "title", "is_active", "order")
    list_filter = ("is_active",)
    search_fields = ("title",)
    ordering = ("order", "-id")
    list_editable = ("is_active", "order")

    @admin.display(description="미리보기")
    def preview(self, obj):
        if not obj.image:
            return "-"
        return format_html(
            '<img src="{}" style="height:40px; border-radius:6px;" />',
            obj.image.url,
        )

# =========================
# 2. 픽업 캐릭터
# =========================
@admin.register(PickupCharacter)
class PickupCharacterAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "preview",
        "name",
        "pickup_type",
        "start_date",
        "end_date",
        "is_active",
        "order",
    )
    list_filter = ("is_active", "pickup_type")
    search_fields = ("name",)
    ordering = ("order", "-id")
    list_editable = ("pickup_type", "is_active", "order")

    @admin.display(description="미리보기")
    def preview(self, obj):
        if not obj.image:
            return "-"
        return format_html(
            '<img src="{}" style="height:40px; border-radius:6px;" />',
            obj.image.url,
        )

# =========================
# 3. 쿠폰 및 보상 (Inline)
# =========================
class CouponRewardInline(admin.TabularInline):
    model = CouponReward
    extra = 1
    fields = ("image", "name", "quantity")

@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "description", "expires_date", "is_active", "order")
    list_filter = ("is_active",)
    search_fields = ("code", "description")
    ordering = ("order", "-id")
    list_editable = ("is_active", "order")

    inlines = [CouponRewardInline]

# =========================
# 4. 다운로드 링크
# =========================
@admin.register(DownloadLink)
class DownloadLinkAdmin(admin.ModelAdmin):
    list_display = ("id", "platform", "url", "is_active", "order")
    list_filter = ("is_active", "platform")
    search_fields = ("platform", "url")
    ordering = ("order", "-id")
    list_editable = ("is_active", "order")

# =========================
# 5. 업데이트 뉴스 (✅ 기능 업그레이드됨)
# =========================
@admin.register(Update)
class UpdateAdmin(admin.ModelAdmin):
    # 목록에 썸네일, 분류, 제목, 날짜, 링크 표시
    list_display = ("preview", "category_badge", "title", "date", "link")
    
    # 필터 기능 (분류별로 모아보기 가능)
    list_filter = ("category", "date")
    
    # 검색 기능
    search_fields = ("title",)
    
    ordering = ("-date",)

    # 썸네일 미리보기
    @admin.display(description="썸네일")
    def preview(self, obj):
        if obj.thumbnail:
            return format_html('<img src="{}" style="height:30px; border-radius:4px;" />', obj.thumbnail.url)
        return "-"

    # 분류 배지 (관리자 페이지용)
    @admin.display(description="분류")
    def category_badge(self, obj):
        colors = {
            'NOTICE': 'gray',
            'UPDATE': 'blue',
            'EVENT': 'orange',
            'DEV_NOTE': 'purple',
            'ISSUE': 'red',
        }
        color = colors.get(obj.category, 'black')
        return format_html(
            '<span style="color:white; background:{}; padding:2px 6px; border-radius:4px; font-weight:bold; font-size:11px;">{}</span>',
            color,
            obj.get_category_display()
        )

# =========================
# 6. 유튜브 영상 (✅ 썸네일 미리보기 로직 추가됨)
# =========================
@admin.register(YoutubeVideo)
class YoutubeVideoAdmin(admin.ModelAdmin):
    # preview 컬럼 추가
    list_display = ("preview", "title", "video_id", "is_active", "created_at")
    list_editable = ("is_active",)
    search_fields = ("title", "video_id")
    ordering = ("-created_at",)

    @admin.display(description="썸네일")
    def preview(self, obj):
        # 1. 직접 올린 썸네일이 있으면 그걸 표시
        if obj.thumbnail:
            return format_html('<img src="{}" style="height:40px; border-radius:4px;" />', obj.thumbnail.url)
        # 2. 없으면 유튜브 ID 기반 자동 썸네일 표시
        elif obj.video_id:
            return format_html('<img src="https://img.youtube.com/vi/{}/mqdefault.jpg" style="height:40px; border-radius:4px;" />', obj.video_id)
        return "-"