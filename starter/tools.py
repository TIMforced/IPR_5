import json
from pathlib import Path

path = Path(__file__).with_name("schedule.json")
with open(path, encoding="utf-8") as file:
    SCHEDULE = json.load(file)


def ping() -> str:
    return "pong"


def lookup_club_room(club_id: str) -> str:
    for club in SCHEDULE:
        if club["club_id"] == club_id:
            return club["room"]
    return "Клуб не найден"
