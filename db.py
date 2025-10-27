from peewee import Model, IntegerField, CharField, SqliteDatabase
from typing import Optional
from config import DB_PATH

db = SqliteDatabase(DB_PATH)
print(f"Using DB: {DB_PATH}")
db.connect()

class CachedAudio(Model):
    id = IntegerField(primary_key=True, index=True)
    yam_id = CharField(unique=True)
    tg_file_id = CharField(unique=True)

    class Meta:
        database = db

with db:
    db.create_tables([CachedAudio])

def get(yam_id: str) -> Optional[CachedAudio]:
    try:
        return CachedAudio.get_or_none(CachedAudio.yam_id == yam_id)
    except Exception as e:
        print(f"Error fetching CachedAudio: {e}")
        return None

def save(yam_id: str, tg_file_id: str) -> CachedAudio:
    try:
        obj, created = CachedAudio.get_or_create(yam_id=yam_id, defaults={"tg_file_id": tg_file_id})
        if not created:
            obj.tg_file_id = tg_file_id
            obj.save()
        return obj
    except Exception as e:
        print(f"Error saving CachedAudio: {e}")
        return None
