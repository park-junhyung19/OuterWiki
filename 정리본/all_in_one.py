import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.files import File
from characters.models import Character

ICON_FOLDER = 'temp_skill_icon'

# 1단계: _icon_id 더미 제거
print("🗑️ 1/2 _icon_id 더미 제거...")
removed = 0
for char in Character.objects.all():
    for i in range(1, 5):
        for j in range(1, 4):
            icon_field = f"skill{i}_effect_{j}_icon"
            icon = getattr(char, icon_field)
            if icon and '_icon_id' in str(icon.name):
                icon.delete(save=False)
                setattr(char, icon_field, None)
                removed += 1
    char.save()
print(f"✅ {removed}개 더미 제거!")

# 2단계: 스마트 매칭
if os.path.exists(ICON_FOLDER):
    image_files = [f for f in os.listdir(ICON_FOLDER) if f.lower().endswith(('.png', '.jpg', '.webp'))]
    print(f"\n🧠 2/2 스마트 매칭 시작! ({len(image_files)}개 아이콘)")
    
    matched = 0
    for char in Character.objects.all():
        for i in range(1, 5):
            for j in range(1, 4):
                text_field = f"skill{i}_effect_{j}"
                icon_field = f"skill{i}_effect_{j}_icon"
                effect_text = getattr(char, text_field, "").strip()
                
                if effect_text and not getattr(char, icon_field):
                    found_file = find_smart_match(char, effect_text, image_files)
                    if found_file:
                        save_icon(char, icon_field, found_file, ICON_FOLDER)
                        matched += 1
        
        char.save()
    
    print(f"✅ {matched}개 아이콘 매칭 완료!")
else:
    print("⚠️ temp_skill_icon 폴더 없음")

print("\n🎉 OuterPedia 아이콘 완벽 복구! 브라우저 새로고침!")

def find_smart_match(char, effect_text, image_files):
    char_context = f"{char.name}"
    full_text = f"{char_context} {effect_text}"
    
    for img in image_files:
        img_name = os.path.splitext(img)[0]
        keywords = img_name.split()
        if len(keywords) >= 1 and all(k in full_text for k in keywords):
            return img
    return None

def save_icon(char, icon_field, found_file, icon_folder):
    file_path = os.path.join(icon_folder, found_file)
    with open(file_path, 'rb') as f:
        current = getattr(char, icon_field)
        if current: current.delete(save=False)
        getattr(char, icon_field).save(found_file, File(f), save=False)
