from django.contrib import admin
from django.utils.html import format_html
# ✅ [수정] CharacterBurst 추가
from .models import Character, PickupReview, GuideCharacter, Boss, BossSkill, DailySearchStat, CharacterEquipment, CharacterBurst

# ==========================================
# 0-1. 전용 장비 인라인 (캐릭터 페이지 내부에 표시)
# ==========================================
class CharacterEquipmentInline(admin.StackedInline):
    model = CharacterEquipment
    can_delete = False
    verbose_name_plural = '전용 장비 설정'
    fk_name = 'character'
    extra = 0 

# ==========================================
# 0-2. [신규] 버스트 스킬 인라인 (트리거 포함)
# ==========================================
class CharacterBurstInline(admin.StackedInline):
    model = CharacterBurst
    can_delete = False
    verbose_name_plural = '🔥 버스트 스킬 설정'
    fk_name = 'character'
    extra = 0
    
    fieldsets = (
        ("발동 조건 설정", {
            # ✅ [수정] trigger_skill 옆에 ap_cost 추가
            "fields": ("trigger_skill", "ap_cost"), 
            "description": "버스트가 발동되는 스킬과 필요한 AP를 입력하세요."
        }),
        ("버스트 단계별 효과", {
            "fields": ("burst_1_desc", "burst_2_desc", "burst_3_desc"),
        }),
    )

# ==========================================
# 1. 캐릭터 관리자 (스킬별 그룹핑 + 효과/아이콘 세트 적용)
# ==========================================
@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ("preview_image", "name", "attribute", "job", "rarity", "search_count")
    list_filter = ("attribute", "job", "rarity", "availability")
    search_fields = ("name",) 
    ordering = ("name",)

    # 리스트에서 이미지 작게 보기
    @admin.display(description="아이콘")
    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width:40px; height:40px; border-radius:4px; object-fit:cover;" />', obj.image.url)
        return "-"

    # 입력 화면 디자인
    fieldsets = (
        ("기본 정보", {
            "fields": (
                "name", "image", "rarity", "attribute", "job", "chain", "role", 
                "availability", "search_count"
            )
        }),
        ("태그 설정", {
            "fields": ("tag1", "tag2", "tag3", "tag4")
        }),
        # ==================== 스킬 1 ====================
        ("⚔️ 스킬 1", {
            "fields": (
                ("skill1_name", "skill1_icon"),
                "skill1_desc", "skill1_enhance", 
                ("skill1_cooldown", "skill1_wg_reduce"),
                ("skill1_effect_1", "skill1_effect_1_icon"),
                ("skill1_effect_2", "skill1_effect_2_icon"),
                ("skill1_effect_3", "skill1_effect_3_icon"),
            ),
            "classes": ("collapse",), 
        }),
        # ==================== 스킬 2 ====================
        ("⚔️ 스킬 2", {
            "fields": (
                ("skill2_name", "skill2_icon"),
                "skill2_desc", "skill2_enhance", 
                ("skill2_cooldown", "skill2_wg_reduce"),
                ("skill2_effect_1", "skill2_effect_1_icon"),
                ("skill2_effect_2", "skill2_effect_2_icon"),
                ("skill2_effect_3", "skill2_effect_3_icon"),
            ),
            "classes": ("collapse",),
        }),
        # ==================== 스킬 3 ====================
        ("🔥 스킬 3 (궁극기)", {
            "fields": (
                ("skill3_name", "skill3_icon"),
                "skill3_desc", "skill3_enhance", 
                ("skill3_cooldown", "skill3_wg_reduce"),
                ("skill3_effect_1", "skill3_effect_1_icon"),
                ("skill3_effect_2", "skill3_effect_2_icon"),
                ("skill3_effect_3", "skill3_effect_3_icon"),
            ),
            "classes": ("collapse",),
        }),
        # ==================== 패시브 ====================
        ("🛡️ 패시브", {
            "fields": (
                ("skill4_name", "skill4_icon"),
                "skill4_desc", "skill4_enhance", 
                ("skill4_cooldown", "skill4_wg_reduce"),
                ("skill4_effect_1", "skill4_effect_1_icon"),
                ("skill4_effect_2", "skill4_effect_2_icon"),
                ("skill4_effect_3", "skill4_effect_3_icon"),
            ),
            "classes": ("collapse",),
        }),
    )

    # ✅ [핵심] 전용 장비 + 버스트 스킬 인라인 함께 등록
    inlines = [CharacterEquipmentInline, CharacterBurstInline]


# ==========================================
# 2. 픽업 리뷰 관리자
# ==========================================
@admin.register(PickupReview)
class PickupReviewAdmin(admin.ModelAdmin):
    list_display = ("character", "title_prefix", "pve_rank", "pvp_rank", "is_active")
    list_editable = ("is_active",)
    search_fields = ("character__name",)
    autocomplete_fields = ["character"] 


# ==========================================
# 3. 가이드 캐릭터 설정
# ==========================================
@admin.register(GuideCharacter)
class GuideCharacterAdmin(admin.ModelAdmin):
    list_display = ("character", "reroll_type", "party_role", "comment")
    list_filter = ("reroll_type", "party_role")
    search_fields = ("character__name",)
    autocomplete_fields = ["character"] 


# ==========================================
# 4. 보스 및 스킬 관리
# ==========================================
class BossSkillInline(admin.StackedInline):
    model = BossSkill
    extra = 0 
    
    fieldsets = (
        ('기본 정보', {
            'fields': (('name', 'icon'),)
        }),
        ('쿨타임 설정', {
            'fields': (('cool_time', 'start_cool_time'),)
        }),
        ('스킬 내용', {
            'fields': ('description',)
        }),
        ('부가 태그 (3칸)', {
            'fields': (('tag_1', 'tag_2', 'tag_3'),)
        }),
    )

@admin.register(Boss)
class BossAdmin(admin.ModelAdmin):
    list_display = ['name', 'element', 'order']
    list_editable = ['order']
    list_filter = ['element']
    search_fields = ['name']
    
    inlines = [BossSkillInline]
    
    autocomplete_fields = ['recommended_characters']


# ==========================================
# 5. 일별 조회수 통계
# ==========================================
@admin.register(DailySearchStat)
class DailySearchStatAdmin(admin.ModelAdmin):
    list_display = ("date", "character", "count")
    list_filter = ("date",)
    ordering = ("-date", "-count")