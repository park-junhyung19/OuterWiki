from datetime import date
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db.models import F 

# 모델 가져오기
from .models import MainBanner, PickupCharacter, Coupon, DownloadLink, Update, YoutubeVideo
from characters.models import PickupReview, Character, DailySearchStat

# =========================================================
# 1. [API] 캐릭터 클릭 시 조회수 증가
# =========================================================
@csrf_exempt
def api_click_character(request, char_id):
    if request.method == 'POST':
        try:
            char = Character.objects.get(pk=char_id)
            
            # 1. 전체 누적 조회수 증가
            char.search_count = F('search_count') + 1
            char.save(update_fields=['search_count'])
            
            # 2. 오늘 날짜 통계 저장
            today = date.today()
            
            daily_stat, created = DailySearchStat.objects.get_or_create(
                character=char, 
                date=today
            )
            
            # 일일 조회수 증가
            daily_stat.count = F('count') + 1
            daily_stat.save(update_fields=['count'])

            daily_stat.refresh_from_db()
            char.refresh_from_db()

            return JsonResponse({
                'status': 'ok', 
                'daily_count': daily_stat.count,
                'total_count': char.search_count
            })
            
        except Character.DoesNotExist:
            return JsonResponse({'status': 'fail', 'message': 'Character not found'}, status=404)
            
    return JsonResponse({'status': 'error'}, status=400)


# =========================================================
# 2. 메인 페이지
# =========================================================
def home(request):
    # 1. 배너 및 기본 데이터
    banners = MainBanner.objects.filter(is_active=True).order_by("order", "-id")
    pickups_qs = PickupCharacter.objects.filter(is_active=True).order_by("order", "-id")
    coupons_qs = Coupon.objects.filter(is_active=True).order_by("order", "-id")
    downloads = DownloadLink.objects.filter(is_active=True).order_by("order", "-id")
    highlight = PickupReview.objects.filter(is_active=True).order_by('-created_at').first()
    
    updates = Update.objects.all().order_by('-date')[:5]
    recent_videos = YoutubeVideo.objects.filter(is_active=True).order_by('-created_at')[:5]

    # 2. [검색용] 전체 캐릭터 데이터
    all_characters = Character.objects.all().values('id', 'name', 'image', 'attribute', 'job')

    # 3. [인기 순위] 오늘의 인기 검색
    today = date.today()
    daily_stats = DailySearchStat.objects.filter(date=today).select_related('character').order_by('-count')[:10]
    
    top_searched = []
    if daily_stats.exists():
        for stat in daily_stats:
            top_searched.append(stat.character)
    else:
        try:
            top_searched_qs = Character.objects.filter(search_count__gt=0).order_by('-search_count')[:10]
            top_searched = list(top_searched_qs)
        except:
            top_searched = []

    # 4. [파티 구성]
    party_buffers = Character.objects.filter(job__contains='지원').order_by('-rarity')[:4]
    party_dealers = Character.objects.filter(job__contains='공격').order_by('-rarity')[:4]
    party_healers = Character.objects.filter(job__contains='회복').order_by('-rarity')[:4]
    party_tanks =   Character.objects.filter(job__contains='방어').order_by('-rarity')[:4]

    # D-Day 계산용 오늘 날짜
    today_date = date.today()

    # 픽업 D-Day
    pickups = []
    for p in pickups_qs:
        days_left = None
        if p.end_date:
            days_left = (p.end_date - today_date).days
        pickups.append({"obj": p, "days_left": days_left})

    # 쿠폰 D-Day
    coupons = []
    for c in coupons_qs:
        days_left = None
        if c.expires_date:
            days_left = (c.expires_date - today_date).days
        coupons.append({"obj": c, "days_left": days_left})

    # ✅ [공략 데이터] - 들여쓰기 수정 완료
    strategies = [
        {'title': '리세마라 공략', 'url': '/guides/reroll/', 'created_at': date.today()},
        {'title': '파티 구성 공략',  'url': '/guides/party/', 'created_at': date.today()},
        {'title': '아지트 관리 완벽 가이드',  'url': '/guides/system/base/', 'created_at': date.today()},
        {'title': '장비 던전 보스별 공략',  'url': '/guides/system/weapon/', 'created_at': date.today()},
        {'title': '유저 공략집 전체 보기',  'url': '/strategies/', 'created_at': date.today()},
    ]

    context = {
        "banners": banners,
        "pickups": pickups,
        "coupons": coupons,
        "downloads": downloads,
        "highlight": highlight,
        "updates": updates,
        "recent_videos": recent_videos,
        
        "all_characters": all_characters,
        "top_searched": top_searched,
        
        "party_buffers": party_buffers,
        "party_dealers": party_dealers,
        "party_healers": party_healers,
        "party_tanks": party_tanks,
        "strategies": strategies,
    }
    
    return render(request, "pages/home.html", context)


# =========================================================
# 3. 게임 소개 페이지
# =========================================================
def game_intro(request):
    return render(request, "pages/game_intro.html")