from datetime import date
from teacher.create_tables import init_db
from teacher.crud import (
    create_teacher ,
    get_teacher,
    get_one_teacher,
    search_teacher_by_first_name,
    search_teacher_by_name,
    update_teacher

    )

init_db()

teachder = get_one_teacher(2)
print(teachder.bio)
