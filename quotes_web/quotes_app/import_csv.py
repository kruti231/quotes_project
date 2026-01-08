import csv
from .models import Quote

def run():
    with open("../quotes.csv", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            Quote.objects.get_or_create(
                quote=row["quote"],
                defaults={
                    "author": row["author"],
                    "tags": row["tags"],
                    "author_profile": row["author_profile"]
                }
            )

    print("✅ CSV Imported Successfully")
