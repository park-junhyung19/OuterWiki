import csv
from django.core.management.base import BaseCommand
from equipments.models import Equipment


class Command(BaseCommand):
    help = "CSV 파일로 장비 대량 등록"

    def handle(self, *args, **options):
        with open("equipments.csv", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            count = 0

            for row in reader:
                if not row.get("name"):
                    continue

                eq_type = row.get("type", "").strip()
                job = row.get("job", "").strip()

                # 무기가 아니면 job은 비우는 게 안전
                if eq_type != "무기":
                    job = ""

                Equipment.objects.get_or_create(
                    name=row["name"].strip(),
                    defaults={
                        "type": eq_type,
                        "job": job,
                        "set_name": row.get("set_name", "").strip(),
                        "desc1": row.get("desc1", "").strip(),
                        "desc2": row.get("desc2", "").strip(),
                        "desc3": row.get("desc3", "").strip(),
                        "passive_text": row.get("passive_text", "").strip(),
                    },
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f"{count}개 등록 완료"))
