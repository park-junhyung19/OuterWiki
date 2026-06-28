from django.shortcuts import render
from urllib.parse import urlencode
from django.db.models import Case, When, Value, IntegerField
from .models import Equipment

def equipment_list(request):
    """
    장비 도감 리스트 뷰
    - 1차 정렬: 종류 (무기 > 장신구 > 방어구)
    - 2차 정렬: 직업 (공격 > 속도 > 마법 > 방어 > 회복)
    - 3차 정렬: 이름 (가나다순)
    """
    
    selected = {
        "type": request.GET.get("type", ""),
        "job": request.GET.get("job", ""),
        "set": request.GET.get("set", ""),
    }

    # 무기/장신구만 직업 필터 허용
    allowed_job_types = ["무기", "장신구"]
    
    if selected["type"] and selected["type"] not in allowed_job_types:
        selected["job"] = ""

    # ✅ [핵심] 1. 커스텀 정렬 로직 적용
    qs = Equipment.objects.annotate(
        # (1) 종류별 정렬: 무기 -> 장신구 -> 방어구
        custom_order=Case(
            When(type="무기", then=Value(1)),
            When(type__in=["장신구", "액세서리", "탈리스만"], then=Value(2)),
            When(type="방어구", then=Value(3)),
            default=Value(4),
            output_field=IntegerField(),
        ),
        # (2) 직업별 정렬: 공격 -> 속도 -> 마법 -> 방어 -> 회복
        job_order=Case(
            When(job="공격형", then=Value(1)),
            When(job="속도형", then=Value(2)),
            When(job="마법형", then=Value(3)),
            When(job="방어형", then=Value(4)),
            When(job="회복형", then=Value(5)),
            default=Value(6), # 직업 없는 경우(방어구 등)는 맨 뒤로
            output_field=IntegerField(),
        )
    ).order_by('custom_order', 'job_order', 'name') 
    # 정렬 우선순위: 종류 > 직업 > 이름

    # 2. 필터 적용
    if selected["type"]:
        qs = qs.filter(type=selected["type"])

    if selected["job"] and selected["type"] in allowed_job_types:
        qs = qs.filter(job=selected["job"])

    if selected["set"]:
        qs = qs.filter(set_name=selected["set"])

    # 3. 필터 옵션 정의
    TYPE_OPTIONS = ["무기", "장신구", "방어구"]
    JOB_OPTIONS = ["공격형", "속도형", "마법형", "방어형", "회복형"] # 화면 표시 순서

    SET_OPTIONS = list(
        Equipment.objects.exclude(set_name="")
        .values_list("set_name", flat=True)
        .distinct()
        .order_by("set_name")
    )

    # 4. URL 생성 헬퍼
    def make_url(**updates):
        params = {k: v for k, v in selected.items() if v}
        for k, v in updates.items():
            if v:
                params[k] = v
            else:
                params.pop(k, None)

        current_type = params.get("type")
        if current_type and current_type not in allowed_job_types:
            params.pop("job", None)

        if not params:
            return request.path 
            
        return request.path + "?" + urlencode(params)

    # 5. UI 생성 헬퍼
    def build_items(key, options):
        items = [{
            "label": "전체", 
            "url": make_url(**{key: ""}), 
            "active": (selected.get(key, "") == "")
        }]
        for opt in options:
            items.append({
                "label": opt, 
                "url": make_url(**{key: opt}), 
                "active": (selected.get(key, "") == opt)
            })
        return items

    filter_ui = {
        "type": build_items("type", TYPE_OPTIONS),
        "job": build_items("job", JOB_OPTIONS),
        "set": build_items("set", SET_OPTIONS),
    }

    return render(request, "equipments/list.html", {
        "equipments": qs,
        "selected": selected,
        "filter_ui": filter_ui,
    })