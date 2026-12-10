### make query

import sqlite3
from createDB import DB_PATH
QUERY = """
    UPDATE Subject
    SET midterm_weight = 0.25,
        final_weight = 0.5,
        lab_weight = 0.25
    WHERE slug = 'bdd';
"""


with sqlite3.connect(DB_PATH) as connection:
    connection.execute("PRAGMA foreign_keys = ON")
    connection.execute(QUERY)
    print("SUCCESS")