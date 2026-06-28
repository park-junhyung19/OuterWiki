import pandas as pd
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from characters.models import Character, CharacterEquipment

class Command(BaseCommand):
    help = '엑셀 파일을 읽어 전용 장비 정보를 업데이트합니다.'

    def handle(self, *args, **kwargs):
        # ✅ 1. 파일 이름 설정 (사용자가 만든 엑셀 파일명 그대로)
        file_name = '아우터플레인 1~2성 전용 장비.xlsx'
        file_path = os.path.join(settings.BASE_DIR, file_name)
        
        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR(f"❌ '{file_name}' 파일이 없습니다."))
            self.stdout.write(self.style.WARNING("   파일을 manage.py와 같은 폴더에 넣어주세요."))
            return

        print(f"📂 엑셀 파일 읽는 중: {file_name}")

        # ✅ 2. 엑셀 읽기 (Pandas)
        try:
            # fillna('') : 빈 칸을 비워두기 위해 사용
            df = pd.read_excel(file_path, engine='openpyxl').fillna('')
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ 엑셀 읽기 실패: {e}'))
            return

        count = 0
        
        # 3. 한 줄씩 읽으면서 DB 업데이트
        for index, row in df.iterrows():
            # ✅ 한글 헤더 '이름' 읽기
            char_name = str(row.get('이름', '')).strip()
            
            if not char_name:
                continue

            # 캐릭터 찾기
            try:
                char = Character.objects.get(name=char_name)
            except Character.DoesNotExist:
                print(f"⚠️ [패스] '{char_name}' 캐릭터가 DB에 없습니다.")
                continue

            # 전용 장비 가져오기 (없으면 생성)
            equip, created = CharacterEquipment.objects.get_or_create(character=char)

            # ✅ 한글 헤더 매핑 ('장비_이름' -> equip.name)
            equip_name = str(row.get('장비_이름', '')).strip()
            
            if equip_name:
                equip.name = equip_name
                equip.main_option = str(row.get('장비_메인', ''))
                equip.option_0 = str(row.get('장비_0강', ''))
                equip.option_10 = str(row.get('장비_10강', ''))
                
                equip.save()

                action = "생성" if created else "업데이트"
                print(f"✅ [{char_name}] 장비 {action}: {equip_name}")
                count += 1
            else:
                print(f"   ⚠️ [{char_name}] 장비 이름이 비어있음")

        print(f"\n✨ 총 {count}개의 장비 정보가 업데이트되었습니다!")