from django.urls import path
from . import views

urlpatterns = [
    # 메인 페이지
    path('', views.home, name='home'),
    
    # 게임 소개 페이지
    path('game-intro/', views.game_intro, name='game_intro'),

    # ✅ [필수 추가] 이 줄이 있어야 클릭 시 조회수 함수(api_click_character)가 실행됩니다!
    path('api/click/<int:char_id>/', views.api_click_character, name='api_click_character'),
]