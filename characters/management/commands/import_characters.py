import csv
from django.core.management.base import BaseCommand
from characters.models import Character


class Command(BaseCommand):
    help = "CSV 파일로 캐릭터 대량 등록"

    def handle(self, *args, **options):
        with open("characters.csv", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            count = 0

            for row in reader:
                if not row.get("name"):
                    continue

                Character.objects.get_or_create(
                    name=row["name"].strip(),
                    defaults={
                        "attribute": row["attribute"].strip(),
                        "job": row["job"].strip(),
                        "chain": row.get("chain", "").strip(),
                        "rarity": int(row["rarity"]),
                        "role": row.get("role", "").strip(),
                    }
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f"{count}명 등록 완료"))
