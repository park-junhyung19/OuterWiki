from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Strategy

def strategy_list(request):
    # ✅ 카테고리 필터
    category_filter = request.GET.get('category')
    
    # ✅ 정렬 (views=인기순, created=최신순, 기본값 created)
    sort = request.GET.get('sort', 'created')
    
    # 기본 쿼리셋
    strategies = Strategy.objects.all()
    
    # 카테고리 필터 적용
    if category_filter:
        strategies = strategies.filter(category=category_filter)
    
    # ✅ 정렬 로직
    if sort == 'views':
        # 인기순 (조회수 높은 순 → 같은 조회수면 최신순)
        strategies = strategies.order_by('-views', '-created_at')
    else:  # created (기본값)
        strategies = strategies.order_by('-created_at')
    
    context = {
        'strategies': strategies,
        'current_category': category_filter,
        'sort': sort,
        'category_choices': Strategy.CATEGORY_CHOICES, # 필터 반복문용
    }
    return render(request, 'strategies/strategies.html', context)

# ✅ 모달 클릭 시 조회수를 올리기 위한 비동기 함수
@require_POST
def increase_view_count(request, pk):
    strategy = get_object_or_404(Strategy, pk=pk)
    
    # 세션 키 생성 (중복 조회수 증가 방지)
    session_key = f"viewed_strategy_{pk}"
    
    if not request.session.get(session_key):
        strategy.views += 1
        strategy.save()
        request.session[session_key] = True
        return JsonResponse({'status': 'success', 'views': strategy.views})
    
    return JsonResponse({'status': 'already_viewed', 'views': strategy.views})

# (기존 페이지 이동용 상세 뷰 - 혹시 모르니 유지)
def strategy_detail(request, pk):
    strategy = get_object_or_404(Strategy, pk=pk)
    session_key = f"viewed_strategy_{strategy.pk}"
    if not request.session.get(session_key):
        strategy.views += 1
        strategy.save()
        request.session[session_key] = True
    return render(request, 'strategies/strategy_detail.html', {'strategy': strategy})