from django.db import models


class Equipment(models.Model):
    TYPE_CHOICES = [
        ("무기", "무기"),
        ("방어구", "방어구"),
        ("장신구", "장신구"),
    ]

    JOB_CHOICES = [
        ("공격형", "공격형"),
        ("속도형", "속도형"),
        ("마법형", "마법형"),
        ("방어형", "방어형"),
        ("회복형", "회복형"),
    ]

    name = models.CharField(max_length=100, unique=True)

    # 종류
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)

    # 무기 전용 직업군
    job = models.CharField(
        max_length=10,
        choices=JOB_CHOICES,
        blank=True,
        default=""
    )

    # 세트 이름 (무기는 비워둠)
    set_name = models.CharField(max_length=50, blank=True, default="")

    # 카드 요약 설명 3줄
    desc1 = models.CharField(max_length=100, blank=True, default="")
    desc2 = models.CharField(max_length=100, blank=True, default="")
    desc3 = models.CharField(max_length=100, blank=True, default="")

    # ✅ 무기 패시브 (긴 설명)
    passive_text = models.TextField(blank=True, default="")

    # 이미지
    image = models.ImageField(upload_to="equipments/", blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
