import csv
import os
import json

def load_raw(data: dict, filename: str) -> None:
    os.makedirs("data/raw", exist_ok=True)
    with open(f"data/raw/{filename}", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Đã lưu raw data vào data/raw/{filename}")


def load_csv(data: list, filename: str)->None:
    os.makedirs("data/processed/",exist_ok=True)
    with open(f"data/processed/{filename}","w",newline="",encoding="utf-8") as f:
        writer = csv.DictWriter(f,fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    print(f"Đã lưu {len(data)} dòng vào data/processed/{filename}")