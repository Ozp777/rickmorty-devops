import csv
from pathlib import Path
from rickmorty_client import iter_characters, filter_earth_origin, to_record

def main(output_path="data/characters.csv", origin_match="contains"):
    Path("data").mkdir(exist_ok=True)
    rows = []
    for ch in iter_characters(species="Human", status="Alive"):
        if filter_earth_origin(ch, origin_match=origin_match):
            rows.append(to_record(ch))

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Name", "Location", "Image"])
        writer.writeheader()
        for r in rows:
            writer.writerow(r)
    print(f"Wrote {len(rows)} rows to {output_path}")

if __name__ == "__main__":
    main()

