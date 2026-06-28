from django.db import models
from django.contrib.auth.models import User

class Strategy(models.Model):
    # ✅ 그룹화된 카테고리
    CATEGORY_CHOICES = [
        ('entry', '입문/리세'),
        ('battle', '파티/전투'),
        ('eqipment', '장비 세팅'),
        ('growth', '성장 던전 (스토리/장비/멸망의 섬)'),
        ('strength', '내실 (아지트/내실)'),
        ('challenge', '도전 콘텐츠 (탑/이레귤러/모나드)'),
        ('guild', '길드'),
        ('daily', '일과/숙제'),
        ('cash', '현질 공략'),
    ]

    title = models.CharField(max_length=200, verbose_name="제목")
    category = models.CharField(
        max_length=20, 
        choices=CATEGORY_CHOICES, 
        default='entry', 
        verbose_name="카테고리"
    )
    
    link_url = models.URLField(blank=True, null=True, verbose_name="외부 링크 (선택)")
    content = models.TextField(blank=True, null=True, verbose_name="내용 (직접 작성)")
    thumbnail = models.ImageField(upload_to='strategy_thumbs/', blank=True, null=True, verbose_name="썸네일")
    views = models.PositiveIntegerField(default=0, verbose_name="조회수")
    
    # ✅ 크롤링용 수정 가능 작성일 (직접 입력)
    created_at = models.DateTimeField(verbose_name="작성일")
    
    # ✅ 핵심 변경: 작성자를 선택 형식이 아닌 '자유 텍스트'로 입력
    # 크롤링해온 원작자 이름을 그대로 타이핑할 수 있습니다.
    author_name = models.CharField(
        max_length=100, 
        default="관리자", 
        verbose_name="작성자(텍스트 입력)"
    )

    # 내 사이트 관리자 계정 연결 (기록용으로 남겨두되 필수 아님)
    admin_user = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        verbose_name="등록 관리자"
    )

    def __str__(self):
        return f"[{self.get_category_display()}] {self.title}"

    class Meta:
        verbose_name = "공략"
        verbose_name_plural = "공략 목록"
        ordering = ['-created_at']