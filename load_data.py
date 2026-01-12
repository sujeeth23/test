import json
from database import *
from model import *
from database import *

Base_data.metadata.create_all(bind=engine_database)

def clean(value):
    if value in ["NaN", None]:
        return None
    return value

db = Session()

with open("test_data.json", "r") as f:
    data_test = json.load(f)

for _, r in data_test.items():
    recipe = Recipe_data(
        title=r.get("title"),
        cuisine=r.get("cuisine"),
        rating=clean(r.get("rating")),
        prep_time=clean(r.get("prep_time")),
        cook_time=clean(r.get("cook_time")),
        total_time=clean(r.get("total_time")),
        description=r.get("description"),
        nutrients=r.get("nutrients"),
        serves=r.get("serves")
    )
    db.add(recipe)

db.commit()
db.close()

print("Data loaded into database")
