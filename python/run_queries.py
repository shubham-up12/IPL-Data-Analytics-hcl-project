import sqlite3

conn = sqlite3.connect("ipl.db")
cursor = conn.cursor()

cursor.execute("""
SELECT batter, SUM(batsman_runs) AS total_runs
FROM deliveries
GROUP BY batter
ORDER BY total_runs DESC
LIMIT 10
""")

print("TOP 10 IPL BATSMEN:")

for row in cursor.fetchall():
    print(row)
cursor.execute("""
SELECT bowler, SUM(total_runs) AS runs_conceded
FROM deliveries
GROUP BY bowler
ORDER BY runs_conceded ASC
LIMIT 10
""")

print("\nBOWLING ANALYSIS:")
for row in cursor.fetchall():
    print(row)
conn.close()
