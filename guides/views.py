from django.shortcuts import render, get_object_or_404
# ✅ Boss 모델을 포함하여 필요한 모델들을 import 합니다.
from characters.models import Character, GuideCharacter, Boss 

# ==========================================
# 0. 가이드 메인 허브 (도서관 책 메뉴 페이지)
# ==========================================
def guide_hub(request):
    """
    가이드를 눌렀을 때 가장 먼저 나오는 메인 페이지입니다.
    이곳에서 '책 모양 UI'로 각 카테고리를 선택할 수 있습니다.
    """
    return render(request, "guides/hub.html")


# ==========================================
# 1. 가이드 상세 (기존 리세마라 내용)
# ==========================================
def index(request):
    """
    기존 리세마라 가이드 페이지입니다.
    """
    top_targets = GuideCharacter.objects.filter(reroll_type='TOP').select_related('character')
    limited_list = GuideCharacter.objects.filter(reroll_type='LIMITED').select_related('character')
    selective_list = GuideCharacter.objects.filter(reroll_type='SELECTIVE').select_related('character')
    custom_list = GuideCharacter.objects.filter(reroll_type='CUSTOM').select_related('character')

    party_buffers = GuideCharacter.objects.filter(party_role='BUFFER').select_related('character')
    party_dealers = GuideCharacter.objects.filter(party_role='DEALER').select_related('character')
    party_healers = GuideCharacter.objects.filter(party_role='HEALER').select_related('character')
    party_tanks = GuideCharacter.objects.filter(party_role='TANK').select_related('character')

    context = {
        "top_targets": top_targets,
        "limited_list": limited_list,
        "selective_list": selective_list,
        "custom_list": custom_list,
        "party_buffers": party_buffers,
        "party_dealers": party_dealers,
        "party_healers": party_healers,
        "party_tanks": party_tanks,
    }
    return render(request, "guides/index.html", context)


# ==========================================
# 2. 리세마라 가이드 (URL 대응용 별칭)
# ==========================================
def reroll(request):
    return index(request)


# ==========================================
# 3. 파티 구성 가이드
# ==========================================
def party(request):
    party_buffers = GuideCharacter.objects.filter(party_role='BUFFER').select_related('character')
    party_dealers = GuideCharacter.objects.filter(party_role='DEALER').select_related('character')
    party_healers = GuideCharacter.objects.filter(party_role='HEALER').select_related('character')
    party_tanks = GuideCharacter.objects.filter(party_role='TANK').select_related('character')

    target_names = [
        "데미우르고스 루나", "그노시스 비엘라", "발렌타인", "모나드 에바",
        "카렌", "아에르",
        "다이안", "비엘라", "넬라"
    ]
    chars = Character.objects.filter(name__in=target_names)
    char_map = {c.name: c for c in chars}

    ex_endgame = [
        {"role": "핵심 버퍼", "char": char_map.get("발렌타인")},
        {"role": "서브 딜러", "char": char_map.get("그노시스 비엘라")},
        {"role": "메인 딜러", "char": char_map.get("데미우르고스 루나")},
        {"role": "메인 힐러", "char": char_map.get("모나드 에바")},
    ]

    sub_dealers = [char_map.get("카렌"), char_map.get("아에르")]
    sub_healers = [char_map.get("다이안"), char_map.get("비엘라"), char_map.get("넬라")]

    context = {
        "party_buffers": party_buffers,
        "party_dealers": party_dealers,
        "party_healers": party_healers,
        "party_tanks": party_tanks,
        "ex_endgame": ex_endgame,
        "sub_dealers": sub_dealers,
        "sub_healers": sub_healers,
    }
    
    return render(request, "guides/party_guide.html", context)


# ==========================================
# 4. 진행 루트
# ==========================================
def progression(request):
    return render(request, "guides/progression_guide.html")


# ==========================================
# 5. 친구/길드 가이드
# ==========================================
def social(request):
    return render(request, "guides/social_guide.html")


# ==========================================
# 6. 시스템 메인 (메뉴판)
# ==========================================
def system(request):
    return render(request, "guides/system_guide.html")


# ==========================================
# 7. 기지(아지트) 가이드
# ==========================================
def base_guide(request):
    return render(request, "guides/base_guide.html")


# ==========================================
# 8. 정밀 토벌(장비) 가이드
# ==========================================
def weapon_guide(request):
    """
    정밀 토벌(장비) 가이드 페이지
    DB에 저장된 Boss 데이터와 추천 캐릭터를 가져옵니다.
    """
    # prefetch_related('skills'): 스킬 데이터도 한 번에 가져와서 성능 최적화
    # order_by('order'): 관리자 페이지에서 정한 순서대로 정렬
    bosses = Boss.objects.prefetch_related('skills').order_by('order')

    target_names = [
        "발렌타인", "아에르", "이터널", "티오", "발레리아",
        "카렌", "베로니카", "라플라스",
        "타마모", "마리안",
        "데미우르고스 루나", "다이안", "노아"
    ]
    chars = Character.objects.filter(name__in=target_names)
    char_map = {c.name: c for c in chars}

    context = {
        "boss_list": bosses,
        "char_map": char_map,
    }
    return render(request, "guides/weapon_guide.html", context)