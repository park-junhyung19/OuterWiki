from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    
    # ✅ 1. 구체적인 기능 앱들 (먼저 검사하게 위에 둡니다)
    path("characters/", include("characters.urls")),
    path("equipments/", include("equipments.urls")),
    path("guides/", include("guides.urls")),
    
    # ✅ 2. 공략 앱
    # strategy/urls.py 안에서 'strategies/'라고 주소를 정의했으니,
    # 여기서는 그냥 include만 해주면 됩니다.
    path('', include('strategy.urls')),

    # ✅ 3. 메인 페이지 (Pages) - [가장 마지막에 배치!]
    # 이유: 빈 주소("")가 다른 주소를 혹시라도 가로채지 않도록 맨 끝에 둡니다.
    path("", include("pages.urls")),
]

# 미디어 파일(이미지) 처리
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)