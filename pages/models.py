from django.db import models

# ==========================================
# 1. 메인 슬라이드 배너
# ==========================================
class MainBanner(models.Model):
    title = models.CharField(max_length=100, verbose_name="배너 제목")
    image = models.ImageField(upload_to="banners/", verbose_name="배너 이미지 (PC)")
    link_url = models.CharField(max_length=200, blank=True, verbose_name="링크 URL")
    order = models.IntegerField(default=0, verbose_name="노출 순서")
    is_active = models.BooleanField(default=True, verbose_name="활성 여부")

    def __str__(self):
        return self.title

# ==========================================
# 2. 픽업 캐릭터 (메인용)
# ==========================================
class PickupCharacter(models.Model):
    PICKUP_TYPES = [
        ("PERMANENT", "상시"),
        ("SEASONAL", "시즈널"),
        ("LIMITED", "한정"),
        ("DEMIURGE", "데미우르고스"),
        ("COLLAB", "콜라보"),
    ]

    name = models.CharField(max_length=50, verbose_name="캐릭터 이름")
    image = models.ImageField(upload_to="pickups/", verbose_name="배너 이미지")
    pickup_type = models.CharField(max_length=20, choices=PICKUP_TYPES, default="PERMANENT", verbose_name="픽업 유형")
    
    start_date = models.DateField(null=True, blank=True, verbose_name="시작일")
    end_date = models.DateField(null=True, blank=True, verbose_name="종료일")
    
    link_url = models.CharField(max_length=200, blank=True, default="#", verbose_name="링크 (가이드 등)")
    order = models.IntegerField(default=0, verbose_name="노출 순서")
    is_active = models.BooleanField(default=True, verbose_name="활성 여부")

    def __str__(self):
        return f"[{self.get_pickup_type_display()}] {self.name}"

# ==========================================
# 3. 쿠폰 정보
# ==========================================
class Coupon(models.Model):
    code = models.CharField(max_length=50, verbose_name="쿠폰 코드")
    description = models.CharField(max_length=100, blank=True, verbose_name="설명")
    expires_date = models.DateField(null=True, blank=True, verbose_name="만료일")
    
    order = models.IntegerField(default=0, verbose_name="노출 순서")
    is_active = models.BooleanField(default=True, verbose_name="활성 여부")

    def __str__(self):
        return self.code

class CouponReward(models.Model):
    coupon = models.ForeignKey(Coupon, on_delete=models.CASCADE, related_name="rewards")
    name = models.CharField(max_length=50, verbose_name="보상 이름 (예: 에테르)")
    quantity = models.IntegerField(default=1, verbose_name="수량")
    image = models.ImageField(upload_to="rewards/", blank=True, null=True, verbose_name="아이콘")

    def __str__(self):
        return f"{self.name} x{self.quantity}"

# ==========================================
# 4. 다운로드 링크 (앱스토어 등)
# ==========================================
class DownloadLink(models.Model):
    PLATFORM_CHOICES = [
        ('GOOGLE', 'Google Play'),
        ('APPLE', 'App Store'),
        ('PC', 'PC Client'),
    ]
    platform = models.CharField(max_length=10, choices=PLATFORM_CHOICES)
    url = models.URLField()
    icon = models.ImageField(upload_to="icons/", blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.get_platform_display()

# ==========================================
# 5. 업데이트 뉴스 (✅ 카테고리/썸네일 기능 포함)
# ==========================================
class Update(models.Model):
    # 카테고리 종류 정의
    CATEGORY_CHOICES = [
        ('NOTICE', '공지사항'),
        ('UPDATE', '업데이트'),
        ('EVENT', '이벤트'),
        ('DEV_NOTE', '개발자 노트'),
        ('ISSUE', '알려진 이슈'),
    ]

    title = models.CharField(max_length=100, verbose_name="제목")
    
    # 카테고리 선택
    category = models.CharField(
        max_length=20, 
        choices=CATEGORY_CHOICES, 
        default='NOTICE', 
        verbose_name="분류"
    )
    
    date = models.DateField(verbose_name="날짜")
    link = models.URLField(blank=True, verbose_name="링크 URL")
    
    # 썸네일 (선택 사항)
    thumbnail = models.ImageField(upload_to="updates/", blank=True, null=True, verbose_name="썸네일")

    def __str__(self):
        return f"[{self.get_category_display()}] {self.title}"

# ==========================================
# 6. 유튜브 영상 (✅ 썸네일 추가 및 들여쓰기 수정됨)
# ==========================================
class YoutubeVideo(models.Model):
    title = models.CharField(max_length=100, verbose_name="영상 제목")
    video_id = models.CharField(max_length=50, verbose_name="유튜브 ID (예: dQw4w9WgXcQ)")
    
    # 썸네일 필드 (들여쓰기 수정 완료)
    thumbnail = models.ImageField(upload_to="youtube_thumbs/", blank=True, null=True, verbose_name="직접 업로드 썸네일")
    
    is_active = models.BooleanField(default=True, verbose_name="노출 여부")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="등록일")

    def __str__(self):
        return self.title