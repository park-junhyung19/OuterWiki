import os
from django.core.management.base import BaseCommand
from django.conf import settings
from django.core.files import File
from characters.models import Character

class Command(BaseCommand):
    help = '폴더 이름(캐릭터명)과 파일 정렬 순서를 이용해 아이콘을 자동 등록합니다. (기존 데이터 보존)'

    def handle(self, *args, **kwargs):
        # 1. temp_icons 폴더 경로 확인
        root_dir = os.path.join(settings.BASE_DIR, 'temp_icons')

        if not os.path.exists(root_dir):
            self.stdout.write(self.style.ERROR(f"❌ '{root_dir}' 폴더가 없습니다. manage.py가 있는 곳에 폴더를 만들어주세요."))
            return

        print(f"📂 폴더 스캔 시작: {root_dir}")

        # 2. temp_icons 안에 있는 폴더들(캐릭터 이름)을 스캔
        for char_name in os.listdir(root_dir):
            char_folder = os.path.join(root_dir, char_name)

            # 폴더가 아니면 건너뜀
            if not os.path.isdir(char_folder):
                continue

            # 3. DB에서 캐릭터 찾기
            try:
                char = Character.objects.get(name=char_name)
            except Character.DoesNotExist:
                print(f"⚠️  [스킵] DB에 '{char_name}' 캐릭터가 없습니다.")
                continue

            print(f"🔍 '{char_name}' 검사 중...")

            # 4. 폴더 안의 이미지 파일들을 "이름순"으로 정렬해서 가져옴
            files = sorted([
                f for f in os.listdir(char_folder) 
                if f.lower().endswith(('.webp', '.png', '.jpg', '.jpeg'))
            ])

            if not files:
                print(f"   - 이미지 파일이 없습니다.")
                continue

            # 5. 순서대로 스킬 1~4에 꽂아넣기
            for i, filename in enumerate(files):
                if i >= 4: break # 스킬은 4개까지만

                skill_num = i + 1
                field_name = f"skill{skill_num}_icon" # skill1_icon 등
                
                # ✅ [핵심 수정] 이미 아이콘이 있는지 확인!
                # getattr(char, field_name)이 값이 있으면(=이미지 있음) 건너뜁니다.
                if getattr(char, field_name):
                    print(f"   ⏭️  [패스] 스킬 {skill_num} 이미 있음")
                    continue

                file_path = os.path.join(char_folder, filename)

                try:
                    with open(file_path, 'rb') as f:
                        getattr(char, field_name).save(filename, File(f), save=True)
                    print(f"   ✅ [등록] 스킬 {skill_num} 추가됨: {filename}")
                except Exception as e:
                    print(f"   ❌ 에러 발생: {e}")

        print("\n✨ 작업이 완료되었습니다!")