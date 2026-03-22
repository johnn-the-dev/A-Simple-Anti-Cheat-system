import sqlite3
import random

connection = sqlite3.connect("telemetry.db")
cursor = connection.cursor()
cursor.execute('DROP TABLE IF EXISTS match_logs')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS match_logs (
        player_id TEXT,
        kills INTEGER,
        accuracy REAL,
        distance_walked REAL,
        chat_warnings INTEGER
    )
''')

connection.commit()

for i in range (1000):
    player_id = f"player_{i + 1}"
    chance = random.randint(1, 100)

    if chance <= 2:
        kills = random.randint(40, 200)
        accuracy = random.uniform(90.0, 100.0)
        distance_walked = random.uniform(1000, 3000)
        chat_warnings = random.randint(0, 3)

    elif chance <= 4:
        kills = random.randint(15, 30)
        accuracy = random.uniform(20.0, 60.0)
        distance_walked = random.uniform(10000, 30000)
        chat_warnings = random.randint(0, 3)

    elif chance <= 7:
        kills = random.randint(15, 30)
        accuracy = random.uniform(20.0, 60.0)
        distance_walked = random.uniform(1000, 3000)
        chat_warnings = random.randint(5, 10)

    else:
        kills = random.randint(0, 30)
        accuracy = random.uniform(0, 60)
        distance_walked = random.uniform(0, 4000)
        chat_warnings = random.randint(0, 1)

    cursor.execute(
                   "INSERT INTO match_logs (player_id, kills, accuracy, distance_walked, chat_warnings) VALUES (?, ?, ?, ?, ?)",
                     (player_id, kills, accuracy, distance_walked, chat_warnings)
                     )

connection.commit()
connection.close()
print("Done")