from database import db

db.add_student(
    "Rahul",
    "1",
    "7",
    "A",
    30
)

print(db.get_all_students())