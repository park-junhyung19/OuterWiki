from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from urllib.parse import urlencode
from .models import Character, PickupReview, CharacterBurst, CharacterEquipment

# ==========================================
# 1. 메인 화면 (필터 로직 개선)
# ==========================================
def index(request):
    # (1) GET 파라미터 가져오기
    attr = request.GET.get('attribute', '')
    job = request.GET.get('job', '')
    chain = request.GET.get('chain', '')
    rarity = request.GET.get('rarity', '')
    availability = request.GET.get('availability', '')

    # (2) 기본 쿼리셋
    chars = Character.objects.all().order_by('name')

    # (3) 필터 적용
    if attr and attr != '전체':
        chars = chars.filter(attribute=attr)
    if job and job != '전체':
        chars = chars.filter(job=job)
    if chain and chain != '전체':
        chars = chars.filter(chain=chain)
    if rarity and rarity != '전체':
        chars = chars.filter(rarity=rarity)
    
    # ✅ 모집 유형 필터 로직 (한정 통합)
    if availability and availability != '전체':
        if availability == 'LIMITED_GROUP':
            # '한정' 선택 시: 한정 + 시즈널 + 콜라보 모두 포함
            chars = chars.filter(availability__in=['LIMITED', 'SEASONAL', 'COLLAB'])
        else:
            # 그 외(데미우르고스, 상시 등)는 그대로 필터링
            chars = chars.filter(availability=availability)

    # ---------------------------------------------------
    # (4) 필터 UI 데이터 생성 함수
    # ---------------------------------------------------
    def make_filter_items(param_name, choices):
        items = []
        current_val = request.GET.get(param_name, '')

        # 1. '전체' 버튼
        params = request.GET.copy()
        if param_name in params:
            del params[param_name]
        
        items.append({
            'label': '전체',
            'value': '전체',
            'url': '?' + params.urlencode() if params else '?',
            'active': (not current_val or current_val == '전체')
        })

        # 2. 각 옵션 버튼
        for val, label in choices:
            params = request.GET.copy()
            params[param_name] = str(val)
            
            items.append({
                'label': label,
                'value': val,
                'url': '?' + params.urlencode(),
                'active': (str(current_val) == str(val))
            })
        return items

    # (5) 필터 목록 정의
    attr_choices = [(c[0], c[0]) for c in Character.ATTRIBUTE_CHOICES]
    job_choices = [(c[0], c[0]) for c in Character.JOB_CHOICES]
    chain_choices = [(c[0], c[0]) for c in Character.CHAIN_CHOICES]
    rarity_choices = [(c[0], c[0]) for c in Character.RARITY_CHOICES]
    
    # ✅ 모집 유형 커스텀 리스트 (순서: 데미 -> 한정(통합) -> 상시)
    avail_custom_choices = [
        ('DEMIURGE', '데미우르고스'),
        ('LIMITED_GROUP', '한정'),  # 한정+시즈널+콜라보 통합
        ('PERMANENT', '상시'),
    ]

    filter_ui = {
        'rarity': make_filter_items('rarity', rarity_choices),
        'attribute': make_filter_items('attribute', attr_choices),
        'job': make_filter_items('job', job_choices),
        'chain': make_filter_items('chain', chain_choices),
        'availability': make_filter_items('availability', avail_custom_choices),
    }

    pickup = PickupReview.objects.filter(is_active=True).first()

    context = {
        'characters': chars,
        'filter_ui': filter_ui,
        'pickup': pickup,
    }
    return render(request, 'characters/list.html', context)


# ==========================================
# 2. API: 모달용 데이터 (스킬 효과 & 장비 추가)
# ==========================================
def character_api_detail(request, character_id):
    character = get_object_or_404(Character, pk=character_id)
    
    # 1. 스킬 정보 (효과 아이콘 포함)
    skills = []
    for i in range(1, 5):
        # 해당 스킬의 효과 3개 가져오기
        effects = []
        for j in range(1, 4):
            eff_text = getattr(character, f'skill{i}_effect_{j}', '')
            eff_icon = getattr(character, f'skill{i}_effect_{j}_icon', None)
            
            if eff_text: # 텍스트가 있을 때만 추가
                effects.append({
                    'text': eff_text,
                    'icon': eff_icon.url if eff_icon else ""
                })

        skills.append({
            'slot': i,
            'name': getattr(character, f'skill{i}_name'),
            'description': getattr(character, f'skill{i}_desc'),
            'tags': '기본' if i==1 else ('쿨타임' if i==2 else ('궁극기' if i==3 else '패시브')),
            'enhance_text': getattr(character, f'skill{i}_enhance', ''),
            'icon': getattr(character, f'skill{i}_icon').url if getattr(character, f'skill{i}_icon') else "",
            'effects': effects, # ✅ 효과 리스트 (프론트엔드에서 사용)
        })

    # 2. 버스트 정보
    burst_data = None
    if hasattr(character, 'burst_skill'):
        b = character.burst_skill
        burst_data = {
            'trigger': int(b.trigger_skill),
            'ap': b.ap_cost,
            'lv1': b.burst_1_desc,
            'lv2': b.burst_2_desc,
            'lv3': b.burst_3_desc,
        }

    # 3. 전용장비 정보 ✅ 모델과 완벽하게 일치
    equip_data = None
    try:
        # 모델의 related_name="character_equipment" 사용
        e = character.character_equipment
        equip_data = {
            'name': e.name,
            'icon': e.icon.url if e.icon else "",
            'main': e.main_option,  # 모델 필드명 정확히
            'lv0': e.option_0,
            'lv10': e.option_10,
        }
    except CharacterEquipment.DoesNotExist:
        equip_data = None

    data = {
        'id': character.id,
        'name': character.name,
        'image': character.image.url if character.image else "",
        'attribute': character.attribute,
        'job': character.job,
        'chain': character.chain,
        'rarity': character.rarity,
        'skills': skills,
        'burst': burst_data,
        'equipment': equip_data,
    }
    return JsonResponse(data)
