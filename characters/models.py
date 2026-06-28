from django.db import models
from django.utils import timezone

# ==========================================
# 1. 기본 캐릭터 모델
# ==========================================
class Character(models.Model):
    ATTRIBUTE_CHOICES = [
        ("불", "불"),
        ("물", "물"),
        ("풀", "풀"),
        ("빛", "빛"),
        ("어둠", "어둠"),
    ]

    JOB_CHOICES = [
        ("공격형", "공격형"),
        ("속도형", "속도형"),
        ("마법형", "마법형"),
        ("방어형", "방어형"),
        ("회복형", "회복형"),
    ]

    CHAIN_CHOICES = [
        ("스타터 전용", "스타터 전용"),
        ("컴패니언", "컴패니언"),
        ("피니셔 전용", "피니셔 전용"),
    ]

    RARITY_CHOICES = [
        (1, "1성"),
        (2, "2성"),
        (3, "3성"),
    ]

    AVAILABILITY_CHOICES = [
        ("PERMANENT", "상시"),
        ("SEASONAL", "시즈널"),
        ("LIMITED", "한정"),
        ("DEMIURGE", "데미우르고스"),
        ("COLLAB", "콜라보"),
    ]

    # ===== 기본 정보 =====
    name = models.CharField(max_length=100, unique=True)
    attribute = models.CharField(max_length=10, choices=ATTRIBUTE_CHOICES)
    job = models.CharField(max_length=10, choices=JOB_CHOICES)
    chain = models.CharField(max_length=20, choices=CHAIN_CHOICES)

    rarity = models.IntegerField(choices=RARITY_CHOICES, default=3)
    role = models.CharField(max_length=30, blank=True, default="")
    availability = models.CharField(
        max_length=20,
        choices=AVAILABILITY_CHOICES,
        default="PERMANENT",
    )

    image = models.ImageField(upload_to="characters/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # 총 누적 조회수 (인기 순위용)
    search_count = models.PositiveIntegerField(default=0, verbose_name="총 누적 조회수")

    # ===== 캐릭터 공통 태그 (최대 4개) =====
    tag1 = models.CharField(max_length=50, blank=True, default="")
    tag2 = models.CharField(max_length=50, blank=True, default="")
    tag3 = models.CharField(max_length=50, blank=True, default="")
    tag4 = models.CharField(max_length=50, blank=True, default="")

    # ===== 스킬 (무조건 4개 고정) =====
    
    # --- Skill 1 ---
    skill1_name = models.CharField(max_length=100, blank=True, default="")
    skill1_desc = models.TextField(blank=True, default="")
    skill1_enhance = models.TextField(blank=True, default="")
    skill1_icon = models.ImageField(upload_to="skills/", blank=True, null=True)
    skill1_wg_reduce = models.IntegerField(blank=True, null=True)
    skill1_cooldown = models.IntegerField(blank=True, null=True)
    
    # ✅ [복구완료] 스킬 1 효과 (텍스트 + 아이콘) 3세트 (길이 255)
    skill1_effect_1 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬1 효과1 텍스트")
    skill1_effect_1_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬1 효과1 아이콘")
    skill1_effect_2 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬1 효과2 텍스트")
    skill1_effect_2_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬1 효과2 아이콘")
    skill1_effect_3 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬1 효과3 텍스트")
    skill1_effect_3_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬1 효과3 아이콘")


    # --- Skill 2 ---
    skill2_name = models.CharField(max_length=100, blank=True, default="")
    skill2_desc = models.TextField(blank=True, default="")
    skill2_enhance = models.TextField(blank=True, default="")
    skill2_icon = models.ImageField(upload_to="skills/", blank=True, null=True)
    skill2_wg_reduce = models.IntegerField(blank=True, null=True)
    skill2_cooldown = models.IntegerField(blank=True, null=True)

    # ✅ [복구완료] 스킬 2 효과 (텍스트 + 아이콘) 3세트
    skill2_effect_1 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬2 효과1 텍스트")
    skill2_effect_1_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬2 효과1 아이콘")
    skill2_effect_2 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬2 효과2 텍스트")
    skill2_effect_2_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬2 효과2 아이콘")
    skill2_effect_3 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬2 효과3 텍스트")
    skill2_effect_3_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬2 효과3 아이콘")


    # --- Skill 3 ---
    skill3_name = models.CharField(max_length=100, blank=True, default="")
    skill3_desc = models.TextField(blank=True, default="")
    skill3_enhance = models.TextField(blank=True, default="")
    skill3_icon = models.ImageField(upload_to="skills/", blank=True, null=True)
    skill3_wg_reduce = models.IntegerField(blank=True, null=True)
    skill3_cooldown = models.IntegerField(blank=True, null=True)

    # ✅ [복구완료] 스킬 3 효과 (텍스트 + 아이콘) 3세트
    skill3_effect_1 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬3 효과1 텍스트")
    skill3_effect_1_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬3 효과1 아이콘")
    skill3_effect_2 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬3 효과2 텍스트")
    skill3_effect_2_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬3 효과2 아이콘")
    skill3_effect_3 = models.CharField(max_length=255, blank=True, default="", verbose_name="스킬3 효과3 텍스트")
    skill3_effect_3_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="스킬3 효과3 아이콘")


    # --- Skill 4 ---
    skill4_name = models.CharField(max_length=100, blank=True, default="")
    skill4_desc = models.TextField(blank=True, default="")
    skill4_enhance = models.TextField(blank=True, default="")
    skill4_icon = models.ImageField(upload_to="skills/", blank=True, null=True)
    skill4_wg_reduce = models.IntegerField(blank=True, null=True)
    skill4_cooldown = models.IntegerField(blank=True, null=True)

    # ✅ [복구완료] 스킬 4 효과 (텍스트 + 아이콘) 3세트
    skill4_effect_1 = models.CharField(max_length=255, blank=True, default="", verbose_name="패시브 효과1 텍스트")
    skill4_effect_1_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="패시브 효과1 아이콘")
    skill4_effect_2 = models.CharField(max_length=255, blank=True, default="", verbose_name="패시브 효과2 텍스트")
    skill4_effect_2_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="패시브 효과2 아이콘")
    skill4_effect_3 = models.CharField(max_length=255, blank=True, default="", verbose_name="패시브 효과3 텍스트")
    skill4_effect_3_icon = models.ImageField(upload_to="skills/effects/", blank=True, null=True, verbose_name="패시브 효과3 아이콘")


    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


# ==========================================
# 2. 메인 화면 픽업 리뷰 배너용 모델
# ==========================================
class PickupReview(models.Model):
    character = models.ForeignKey(Character, on_delete=models.CASCADE)
    title_prefix = models.CharField(max_length=50, default="푸른 섬광의 검희,", help_text="캐릭터 이름 위에 들어갈 수식어")
    description = models.TextField(help_text="배너에 들어갈 상세 설명입니다.")
    pve_rank = models.CharField(max_length=10, default="SS")
    pvp_rank = models.CharField(max_length=10, default="S+")
    recommend_equip = models.CharField(max_length=50, default="속도 / 치명")
    is_active = models.BooleanField(default=False, verbose_name="메인 노출")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[리뷰] {self.character.name}"


# ==========================================
# 3. 가이드 캐릭터 설정 (리세/파티)
# ==========================================
class GuideCharacter(models.Model):
    REROLL_TYPE_CHOICES = [
        ('TOP', '🏆 최우선 목표 (0티어/데미)'),
        ('LIMITED', '💎 한정/시즈널 (기간 한정)'),
        ('SELECTIVE', '🎫 선별 영입 (확정권)'),
        ('CUSTOM', '🎯 커스텀 영입 (픽업 선택)'),
        ('NONE', '리세 추천 안함'),
    ]
    ROLE_CHOICES = [
        ('BUFFER', '버퍼'), ('DEALER', '딜러'), ('HEALER', '힐러'), ('TANK', '탱커'), ('NONE', '파티 추천 안함'),
    ]
    character = models.ForeignKey(Character, on_delete=models.CASCADE, verbose_name="캐릭터")
    reroll_type = models.CharField(max_length=10, choices=REROLL_TYPE_CHOICES, default='NONE', verbose_name="[리세] 분류")
    party_role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='NONE', verbose_name="[파티] 역할")
    comment = models.CharField(max_length=100, blank=True, verbose_name="추천 코멘트", help_text="예: 필수 버퍼, 광역 딜러 등")

    def __str__(self):
        return f"{self.character.name} ({self.get_reroll_type_display()})"

    class Meta:
        verbose_name = "가이드 캐릭터 설정"
        verbose_name_plural = "가이드 캐릭터 설정"
        ordering = ['reroll_type', 'character__name']


# ==========================================
# 4. 보스 및 스킬 정보
# ==========================================
class Boss(models.Model):
    ELEMENT_CHOICES = [
        ('FIRE', '화염'), ('WATER', '수속성'), ('EARTH', '지속성'), ('LIGHT', '빛'), ('DARK', '어둠'),
    ]
    name = models.CharField(max_length=50, verbose_name="보스 이름")
    element = models.CharField(max_length=10, choices=ELEMENT_CHOICES, verbose_name="속성")
    image = models.ImageField(upload_to='bosses/', verbose_name="보스 이미지")
    description = models.TextField(verbose_name="공략 핵심 요약 (짧게)")
    order = models.IntegerField(default=0, verbose_name="표시 순서")
    recommended_characters = models.ManyToManyField(
        Character, blank=True, related_name="recommended_bosses", verbose_name="추천 캐릭터 덱"
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "보스"
        verbose_name_plural = "보스 목록"
        ordering = ['order']

class BossSkill(models.Model):
    boss = models.ForeignKey(Boss, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=50, verbose_name="스킬 이름")
    icon = models.ImageField(upload_to='boss_skills/', blank=True, null=True, verbose_name="스킬 아이콘")
    cool_time = models.CharField(max_length=20, blank=True, default="-", verbose_name="쿨타임")
    start_cool_time = models.CharField(max_length=20, blank=True, default="0", verbose_name="시작 쿨타임")
    description = models.TextField(verbose_name="스킬 효과 (본문)")
    tag_1 = models.CharField(max_length=50, blank=True, verbose_name="부가효과 1 (예: 화상)")
    tag_2 = models.CharField(max_length=50, blank=True, verbose_name="부가효과 2 (예: 해제불가)")
    tag_3 = models.CharField(max_length=50, blank=True, verbose_name="부가효과 3 (예: 광폭화)")

    def __str__(self):
        return f"{self.boss.name} - {self.name}"


# ==========================================
# 5. 일별 조회수 통계 (오늘의 인기 캐릭터용)
# ==========================================
class DailySearchStat(models.Model):
    character = models.ForeignKey(Character, on_delete=models.CASCADE, related_name='daily_stats')
    date = models.DateField(default=timezone.now, verbose_name="날짜")
    count = models.PositiveIntegerField(default=0, verbose_name="일일 조회수")

    class Meta:
        unique_together = ('character', 'date') # 하루에 한 캐릭터는 하나의 통계 행만 가짐
        verbose_name = "일별 조회수 통계"
        verbose_name_plural = "일별 조회수 통계"
        ordering = ['-date', '-count']

    def __str__(self):
        return f"[{self.date}] {self.character.name} : {self.count}회"


# ==========================================
# 6. 전용 장비 (CharacterEquipment)
# ==========================================
class CharacterEquipment(models.Model):
    # 캐릭터 하나당 전용장비 하나 (1:1 관계)
    character = models.OneToOneField(
        Character, 
        on_delete=models.CASCADE, 
        related_name="character_equipment", 
        verbose_name="착용 캐릭터"
    )
    
    name = models.CharField(max_length=50, verbose_name="장비 이름")
    icon = models.ImageField(upload_to="equipments/character/", blank=True, null=True, verbose_name="장비 아이콘")
    
    # ✅ 요청하신 옵션 3가지 추가 (메인 / 0강 / 10강)
    main_option = models.TextField(verbose_name="메인 옵션 (기본 능력치)", help_text="예: 공격력 +150")
    option_0 = models.TextField(verbose_name="0강화 옵션", help_text="0강화 시 해금되는 효과")
    option_10 = models.TextField(verbose_name="10강화 옵션", help_text="10강화 시 해금되는 효과")

    def __str__(self):
        return f"{self.character.name} 전용장비 - {self.name}"

    class Meta:
        verbose_name = "전용 장비"
        verbose_name_plural = "전용 장비 목록"


# ==========================================
# 7. 버스트 스킬 (트리거 포함) - [✅ 신규 추가]
# ==========================================
class CharacterBurst(models.Model):
    character = models.OneToOneField(
        Character,
        on_delete=models.CASCADE,
        related_name="burst_skill",
        verbose_name="보유 캐릭터"
    )

    # ✅ [핵심] 몇 번째 스킬에서 버스트가 나가는지 선택 (트리거)
    TRIGGER_CHOICES = [
        ('1', '1스킬'),
        ('2', '2스킬'),
        ('3', '3스킬 (궁극기)'),
    ]
    trigger_skill = models.CharField(
        max_length=5, 
        choices=TRIGGER_CHOICES, 
        default='3', 
        verbose_name="버스트 발동 스킬",
        help_text="몇 번 스킬을 쓸 때 버스트가 발동되는지 선택하세요."
    )

# ✅ [신규 추가] AP 소모량 (유연하게 텍스트로)
    ap_cost = models.CharField(
        max_length=50, 
        default="0", 
        verbose_name="버스트 AP", 
        help_text="예: 80 / 120 / 160"
    )

    # 버스트 효과 텍스트
    burst_1_desc = models.TextField(verbose_name="버스트 Lv.1 효과", blank=True)
    burst_2_desc = models.TextField(verbose_name="버스트 Lv.2 효과", blank=True)
    burst_3_desc = models.TextField(verbose_name="버스트 Lv.3 효과", blank=True)

    def __str__(self):
        return f"{self.character.name} 버스트 정보 (Trig: {self.trigger_skill})"

    class Meta:
        verbose_name = "버스트 스킬"
        verbose_name_plural = "버스트 스킬 목록"