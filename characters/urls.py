from django.urls import path
from . import views

app_name = 'characters'

urlpatterns = [
    # 1. 메인 리스트 (필터 + 캐릭터 목록)
    path('', views.index, name='index'),

    # 2. 모달용 데이터 API
    path('api/<int:character_id>/', views.character_api_detail, name='character_api_detail'),
]