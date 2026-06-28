import os
import django
import openpyxl

# 1. 장고 설정 로드
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from characters.models import Character, CharacterBurst

def get_val(row, header_map, col_name):
    """엑셀 행에서 원하는 컬럼의 값을 안전하게 가져옵니다."""
    if col_name not in header_map:
        return ''
    val = row[header_map[col_name]]
    # 값이 없으면 빈 문자열, 있으면 문자열로 변환 후 공백 제거
    return str(val).strip() if val is not None else ''

def str_to_int(value):
    """문자열을 숫자로 변환 (1.0 같은 실수형 문자도 정수로)"""
    if not value:
        return 0
    try:
        return int(float(value))
    except ValueError:
        return 0

def import_excel_data():
    # ✅ 파일명 설정 (올려주신 파일명 그대로)
    file_path = '아우터플레인 1~2성 정보.xlsx'

    if not os.path.exists(file_path):
        print(f"❌ 오류: '{file_path}' 파일을 찾을 수 없습니다.")
        print("   파일을 manage.py가 있는 폴더에 넣어주세요.")
        return

    print(f"🚀 '{file_path}' 엑셀 파일 로딩 중...")
    
    # 엑셀 파일 열기 (data_only=True: 수식이 아닌 값만 가져옴)
    wb = openpyxl.load_workbook(file_path, data_only=True)
    ws = wb.active  # 첫 번째 시트 선택

    # 1. 헤더 처리 (첫 번째 줄)
    # 엑셀의 1행을 읽어서 { '이름': 0, '성급': 1 ... } 형태로 맵핑
    headers = [cell.value for cell in ws[1]]
    header_map = {h: i for i, h in enumerate(headers) if h}

    print(f"📋 컬럼 확인 완료: {len(header_map)}개 항목")

    success_count = 0
    skip_count = 0

    # 2. 데이터 반복 (2번째 줄부터 끝까지)
    # min_row=2: 헤더 제외
    for row in ws.iter_rows(min_row=2, values_only=True):
        char_name = get_val(row, header_map, '이름')
        
        # 이름이 없으면 빈 줄로 간주하고 패스
        if not char_name:
            continue

        # 캐릭터 생성 또는 가져오기
        char, created = Character.objects.get_or_create(name=char_name)

        # --- [안전 장치] ---
        # 스킬1 설명이 이미 있고, 이번에 새로 만든 게 아니라면 패스 (기존 데이터 보호)
        if char.skill1_desc and not created:
            print(f"PASS: [{char_name}] 이미 데이터가 있습니다.")
            skip_count += 1
            continue

        print(f"📥 업데이트 중: [{char_name}]...")

        # --- 데이터 입력 시작 ---
        char.rarity = str_to_int(get_val(row, header_map, '성급'))
        char.attribute = get_val(row, header_map, '속성')
        char.job = get_val(row, header_map, '직업')
        char.chain = get_val(row, header_map, '체인')

        # 스킬 1
        char.skill1_name = get_val(row, header_map, '스킬1_이름')
        char.skill1_desc = get_val(row, header_map, '스킬1_설명')
        char.skill1_enhance = get_val(row, header_map, '스킬1_강화')
        char.skill1_cooldown = str_to_int(get_val(row, header_map, '스킬1_쿨타임'))
        char.skill1_wg_reduce = str_to_int(get_val(row, header_map, '스킬1_WG'))
        char.skill1_effect_1 = get_val(row, header_map, '스킬1_효과1')
        char.skill1_effect_2 = get_val(row, header_map, '스킬1_효과2')

        # 스킬 2
        char.skill2_name = get_val(row, header_map, '스킬2_이름')
        char.skill2_desc = get_val(row, header_map, '스킬2_설명')
        char.skill2_enhance = get_val(row, header_map, '스킬2_강화')
        char.skill2_cooldown = str_to_int(get_val(row, header_map, '스킬2_쿨타임'))
        char.skill2_wg_reduce = str_to_int(get_val(row, header_map, '스킬2_WG'))
        char.skill2_effect_1 = get_val(row, header_map, '스킬2_효과1')
        char.skill2_effect_2 = get_val(row, header_map, '스킬2_효과2')

        # 스킬 3
        char.skill3_name = get_val(row, header_map, '스킬3_이름')
        char.skill3_desc = get_val(row, header_map, '스킬3_설명')
        char.skill3_enhance = get_val(row, header_map, '스킬3_강화')
        char.skill3_cooldown = str_to_int(get_val(row, header_map, '스킬3_쿨타임'))
        char.skill3_wg_reduce = str_to_int(get_val(row, header_map, '스킬3_WG'))
        char.skill3_effect_1 = get_val(row, header_map, '스킬3_효과1')
        char.skill3_effect_2 = get_val(row, header_map, '스킬3_효과2')

        # 패시브 (Skill 4)
        char.skill4_name = get_val(row, header_map, '패시브_이름')
        char.skill4_desc = get_val(row, header_map, '패시브_설명')
        char.skill4_enhance = get_val(row, header_map, '패시브_강화')
        char.skill4_effect_1 = get_val(row, header_map, '패시브_효과1')
        char.skill4_effect_2 = get_val(row, header_map, '패시브_효과2')

        char.save()

        # 버스트 정보
        trigger = get_val(row, header_map, '버스트_발동(1/2/3)')
        ap_cost = get_val(row, header_map, '버스트_AP')
        burst_lv1 = get_val(row, header_map, '버스트_Lv1')

        if trigger or ap_cost or burst_lv1:
            burst, _ = CharacterBurst.objects.get_or_create(character=char)
            # 트리거가 1, 2, 3 중 하나면 넣고 아니면 기본값 3
            burst.trigger_skill = trigger if trigger in ['1', '2', '3'] else '3'
            burst.ap_cost = ap_cost
            burst.burst_1_desc = burst_lv1
            burst.burst_2_desc = get_val(row, header_map, '버스트_Lv2')
            burst.burst_3_desc = get_val(row, header_map, '버스트_Lv3')
            burst.save()

        success_count += 1

    print("-" * 50)
    print(f"✅ 엑셀 데이터 입력 완료!")
    print(f"   - 성공: {success_count}건")
    print(f"   - 패스(기존 데이터): {skip_count}건")

if __name__ == "__main__":
    import_excel_data()