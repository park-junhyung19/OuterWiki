import pandas as pd
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from characters.models import Character, CharacterBurst

class Command(BaseCommand):
    help = '엑셀 파일을 읽어 버스트 스킬(트리거, AP 포함)을 업데이트합니다.'

    def handle(self, *args, **kwargs):
        # 1. 파일 확인 (burst_data.xlsx)
        file_path = os.path.join(settings.BASE_DIR, 'burst_data.xlsx')
        
        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR('❌ burst_data.xlsx 파일이 없습니다! manage.py 옆에 엑셀 파일이 있는지 확인해주세요.'))
            return

        print(f"📂 버스트 데이터 읽는 중: {file_path}")
        
        # 2. 엑셀 읽기
        # trigger와 ap는 숫자일 수도 있고 문자일 수도 있어서, 안전하게 무조건 문자(str)로 읽습니다.
        df = pd.read_excel(file_path, engine='openpyxl', dtype={'trigger': str, 'ap': str}).fillna('')
        
        count = 0
        for index, row in df.iterrows():
            # 엑셀의 'name' 컬럼 읽기
            char_name = str(row['name']).strip()
            if not char_name: continue

            # 3. 캐릭터 찾기
            try:
                char = Character.objects.get(name=char_name)
            except Character.DoesNotExist:
                print(f"⚠️ [패스] '{char_name}' 캐릭터를 찾을 수 없습니다.")
                continue

            # 4. 버스트 모델 가져오기 (없으면 생성)
            burst, created = CharacterBurst.objects.get_or_create(character=char)

            # --- 데이터 업데이트 ---

            # (1) 트리거 스킬 (소수점 제거: 2.0 -> 2)
            if row['trigger']:
                clean_trigger = str(row['trigger']).split('.')[0].strip()
                burst.trigger_skill = clean_trigger

            # (2) AP 소모량 (그대로 저장)
            if row['ap']:
                burst.ap_cost = str(row['ap']).strip()

            # (3) 버스트 설명 텍스트
            if row['burst_1']: burst.burst_1_desc = row['burst_1']
            if row['burst_2']: burst.burst_2_desc = row['burst_2']
            if row['burst_3']: burst.burst_3_desc = row['burst_3']
            
            burst.save()
            print(f"✅ {char_name}: 트리거({burst.trigger_skill}) / AP({burst.ap_cost}) 업데이트 완료")
            count += 1

        print(f"\n✨ 총 {count}명의 버스트 스킬 정보가 저장되었습니다!")