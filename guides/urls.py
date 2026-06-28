from django.urls import path
from . import views

urlpatterns = [
    # 1. 가이드 메인 허브 (이제 가이드를 누르면 가장 먼저 '책 메뉴' 페이지가 뜹니다)
    path("", views.guide_hub, name="guides_hub"),
    
    # 2. 리세마라 상세 가이드 (기존 메인 페이지였던 리세마라 가이드의 전용 주소입니다)
    path("reroll/", views.index, name="guides_index"),
    
    # 리세마라 별칭 URL (기존 링크 호환용)
    path("reroll-guide/", views.reroll, name="guides_reroll"),
    
    # 3. 파티 구성
    path("party/", views.party, name="guides_party"),

    # 4. 진행 루트
    path("progression/", views.progression, name="guides_progression"),

    # 5. 친구/길드
    path("social/", views.social, name="guides_social"),

    # 6. 시스템 메인 (메뉴판)
    path("system/", views.system, name="guides_system"),

    # 7. 기지 가이드
    path("system/base/", views.base_guide, name="guides_base"),
    
    # 8. 정밀 토벌(장비) 가이드
    path("system/weapon/", views.weapon_guide, name="guides_weapon"),
]