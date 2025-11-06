from fastapi import FastAPI
from src.rickmorty_client import iter_characters, filter_earth_origin, to_record

app = FastAPI(title="Rick & Morty Characters Service")

@app.get("/healthcheck")
def healthcheck():
    return {"status": "ok"}

@app.get("/characters")
def get_characters(origin_match: str = "contains"):
    rows = []
    for ch in iter_characters(species="Human", status="Alive"):
        if filter_earth_origin(ch, origin_match=origin_match):
            rows.append(to_record(ch))
    return {"count": len(rows), "results": rows}

