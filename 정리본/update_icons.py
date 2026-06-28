import os
import django

# 1. 장고 설정 불러오기 (서버 켜는 것과 똑같은 환경을 만듭니다)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.files import File
from characters.models import Character

def auto_match_icons():
    # 아이콘 폴더 이름
    ICON_FOLDER = 'temp_skill_icon'
    
    if not os.path.exists(ICON_FOLDER):
        print(f"❌ 오류: '{ICON_FOLDER}' 폴더가 없습니다.")
        return

    print("🔄 자동 매칭을 시작합니다...")
    
    updated_count = 0
    
    # 2. 모든 캐릭터 순회
    for char in Character.objects.all():
        is_changed = False
        
        # 스킬 1~4, 효과 1~3 검사
        for i in range(1, 5):
            for j in range(1, 4):
                text_field = f"skill{i}_effect_{j}"
                icon_field = f"skill{i}_effect_{j}_icon"
                
                # 텍스트 가져오기
                effect_name = getattr(char, text_field).strip()
                
                # 텍스트는 있는데, 아이콘이 비어있으면?
                if effect_name and not getattr(char, icon_field):
                    # 파일 찾기 (jpg, png 등)
                    for ext in ['.png', '.jpg', '.jpeg', '.webp']:
                        filename = f"{effect_name}{ext}"
                        file_path = os.path.join(ICON_FOLDER, filename)
                        
                        if os.path.exists(file_path):
                            with open(file_path, 'rb') as f:
                                getattr(char, icon_field).save(filename, File(f), save=False)
                            print(f"✅ [{char.name}] '{effect_name}' 아이콘 등록 성공!")
                            is_changed = True
                            break # 찾았으면 다음 효과로
        
        # 3. 변경사항 저장
        if is_changed:
            char.save()
            updated_count += 1

    print(f"\n🎉 작업 완료! 총 {updated_count}명의 캐릭터가 업데이트 되었습니다.")

if __name__ == "__main__":
    auto_match_icons()