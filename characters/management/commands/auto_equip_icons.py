import os
from django.core.management.base import BaseCommand
from django.conf import settings
from django.core.files import File
from characters.models import Character, CharacterEquipment

class Command(BaseCommand):
    help = '파일 이름(캐릭터명)과 일치하는 캐릭터의 전용 장비 아이콘을 등록합니다.'

    def handle(self, *args, **kwargs):
        # 1. temp_equips 폴더 확인
        root_dir = os.path.join(settings.BASE_DIR, 'temp_equips')

        if not os.path.exists(root_dir):
            self.stdout.write(self.style.ERROR(f"❌ '{root_dir}' 폴더가 없습니다. manage.py 옆에 폴더를 만들어주세요."))
            return

        print(f"📂 장비 폴더 스캔 시작: {root_dir}")

        # 2. 폴더 안에 있는 파일들을 하나씩 검사
        # 확장자가 이미지인 파일만 골라냅니다.
        files = [f for f in os.listdir(root_dir) if f.lower().endswith(('.webp', '.png', '.jpg', '.jpeg'))]
        
        count = 0

        for filename in files:
            # 파일 이름에서 확장자 제거 (예: '델타.webp' -> '델타')
            char_name, ext = os.path.splitext(filename)

            # 3. DB에서 캐릭터 찾기
            try:
                char = Character.objects.get(name=char_name)
            except Character.DoesNotExist:
                print(f"⚠️  [실패] '{char_name}' 캐릭터를 찾을 수 없습니다. (파일 이름 오타 확인)")
                continue

            # 4. 그 캐릭터의 전용 장비 데이터 가져오기 (없으면 새로 만듦!)
            # get_or_create를 쓰면 데이터가 없어도 에러 안 나고 만들어줍니다.
            equip, created = CharacterEquipment.objects.get_or_create(
                character=char,
                defaults={
                    'name': f"{char_name}의 전용무기", # 이름 임시 설정
                    'main_option': "-",
                    'option_0': "-",
                    'option_10': "-"
                }
            )

            # 5. 아이콘 저장
            file_path = os.path.join(root_dir, filename)
            try:
                with open(file_path, 'rb') as f:
                    equip.icon.save(filename, File(f), save=True)
                
                action = "새로 생성 및 등록" if created else "아이콘 업데이트"
                print(f"  ✅ {char_name} 장비: {action} 완료!")
                count += 1
            except Exception as e:
                print(f"  ❌ 에러 발생: {e}")

        print(f"\n✨ 총 {count}개의 장비 아이콘 처리가 끝났습니다!")