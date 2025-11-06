import requests

BASE = "https://rickandmortyapi.com/api"

def iter_characters(species="Human", status="Alive"):
    """מאחזר דמויות בעמודים עם סינון בסיסי מה-API (species/status),
    ומחזיר איטרציה על כל התוצאות (כולל עמודים הבאים)."""
    url = f"{BASE}/character"
    params = {"species": species, "status": status, "page": 1}
    while True:
        resp = requests.get(url, params=params, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        for ch in data.get("results", []):
            yield ch
        next_url = data.get("info", {}).get("next")
        if not next_url:
            break
        # העמוד הבא מוחזר כ-URL מלא – נשתמש בו:
        url = next_url
        params = {}  # כבר בתוך ה-next
        

def filter_earth_origin(char, origin_match="contains"):
    """מסנן דמות שמוצאה מכיל/שווה ל'**Earth**' לפי origin.name.
    origin_match: 'contains' או 'equals'."""
    origin = (char.get("origin") or {}).get("name") or ""
    if origin_match == "equals":
        return origin == "Earth"
    return "Earth" in origin  # ברירת מחדל: מכיל "Earth"


def to_record(char):
    """ממפה את השדות ל-Name/Location/Image."""
    name = char.get("name", "")
    location = (char.get("location") or {}).get("name", "")
    image = char.get("image", "")
    return {"Name": name, "Location": location, "Image": image}

