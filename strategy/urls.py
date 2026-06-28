from django.urls import path
from . import views

urlpatterns = [
    # 공략 리스트 페이지
    path('strategies/', views.strategy_list, name='strategy_list'),
    
    # ✅ 모달 클릭 시 조회수 증가를 위한 API 경로
    path('strategies/increase-view/<int:pk>/', views.increase_view_count, name='increase_view'),
    
    # 기존 상세 페이지 경로 (유지)
    path('strategies/<int:pk>/', views.strategy_detail, name='strategy_detail'),
]