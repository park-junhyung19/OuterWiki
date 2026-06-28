from django.contrib import admin
from django.utils.html import format_html
from django.db import models  
from .models import Strategy

@admin.register(Strategy)
class StrategyAdmin(admin.ModelAdmin):
    # ✅ author -> author_name으로 수정
    list_display = ('title', 'category_display', 'created_at', 'views', 'thumbnail_preview', 'author_name')
    
    # ✅ author 필터 제거 (models.py에 없으므로 에러 유발 방지)
    list_filter = ('category', 'created_at')
    
    search_fields = ('title', 'content', 'author_name')
    list_editable = ('views',)
    list_per_page = 25
    
    # ✅ 필드 그룹화 (models.py 필드명과 일치시킴)
    fieldsets = (
        ('📋 기본 정보', {
            'fields': ('title', 'category', 'created_at'),
            'classes': ('wide',),
        }),
        ('🔗 링크 / 내용', {
            'fields': ('link_url', 'content'),
            'classes': ('collapse',),
        }),
        ('🖼️ 이미지 / 작성자', {
            # ✅ author -> author_name, admin_user로 변경
            'fields': ('thumbnail', 'views', 'author_name', 'admin_user'),
            'classes': ('collapse',),
        }),
    )
    
    # 썸네일 미리보기
    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" style="max-height: 50px; max-width: 80px; border-radius: 4px;" />',
                obj.thumbnail.url
            )
        return "없음"
    thumbnail_preview.short_description = "썸네일"
    
    # 한글 카테고리 표시
    def category_display(self, obj):
        return obj.get_category_display()
    category_display.short_description = "카테고리"
    category_display.admin_order_field = 'category'
    
    # 작성일 위젯 (달력)
    formfield_overrides = {
        models.DateTimeField: {'widget': admin.widgets.AdminSplitDateTime},
    }
    
    # Bulk Actions (일괄 작업)
    actions = ['mark_as_popular']
    
    def mark_as_popular(self, request, queryset):
        updated = queryset.update(views=1000)
        self.message_user(request, f'{updated}개 공략을 인기글로 설정했습니다.')
    mark_as_popular.short_description = "인기글로 설정 (조회수 1000)"