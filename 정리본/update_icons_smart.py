import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.files import File
from characters.models import Character

def smart_match_icons():
    ICON_FOLDER = 'temp_skill_icon'
    
    if not os.path.exists(ICON_FOLDER):
        print(f"❌ '{ICON_FOLDER}' 폴더 없음")
        return

    image_files = [f for f in os.listdir(ICON_FOLDER) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]
    print(f"🧠 캐릭터 우선 스마트 매칭! 아이콘: {len(image_files)}개")
    
    updated_count = 0
    
    for char in Character.objects.all():
        print(f"\n🔍 [{char.name}]")
        is_changed = False
        
        for i in range(1, 5):
            for j in range(1, 4):
                text_field = f"skill{i}_effect_{j}"
                icon_field = f"skill{i}_effect_{j}_icon"
                
                effect_text = getattr(char, text_field, "").strip()
                if effect_text:
                    found_file = find_smart_match(char, effect_text, image_files)
                    if found_file:
                        save_icon(char, icon_field, found_file, ICON_FOLDER)
                        print(f"   ✅ [{char.name}] '{effect_text[:15]}...' → {found_file}")
                        is_changed = True

        if is_changed:
            char.save()
            updated_count += 1
            print(f"   💾 [{char.name}] 저장 완료!")

    print(f"\n🎉 완료! {updated_count}명 업데이트!")

def find_smart_match(char, effect_text, image_files):
    """🔥 1.캐릭터키워드 → 2.정확키워드 → 3.단일키워드"""
    
    char_context = f"{char.name} {getattr(char, 'attribute', '')}"
    
    # 1️⃣ 최우선: 캐릭터 키워드 (리세_댄스.jpg)
    for img in image_files:
        img_name = os.path.splitext(img)[0]
        if char.name in img_name or any(kw in img_name for kw in char_context.split()):
            if any(kw in effect_text for kw in img_name.split()):
                return img
    
    # 2️⃣ 정확 키워드 (공격력 증가.jpg)
    for img in image_files:
        img_name = os.path.splitext(img)[0]
        keywords = img_name.split()
        if len(keywords) >= 2 and all(k in effect_text for k in keywords):
            return img
    
    # 3️⃣ 단일 키워드
    for img in image_files:
        img_name = os.path.splitext(img)[0]
        if img_name in effect_text:
            return img
    
    return None

def save_icon(char, icon_field, found_file, icon_folder):
    file_path = os.path.join(icon_folder, found_file)
    with open(file_path, 'rb') as f:
        current = getattr(char, icon_field)
        if current:
            current.delete(save=False)
        getattr(char, icon_field).save(found_file, File(f), save=False)

if __name__ == "__main__":
    smart_match_icons()
