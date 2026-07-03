import pymysql
import time

connection = None

for i in range(15):
    try:
        connection = pymysql.connect(
            host="mysql",
            user="root",
            password="password123",
            database="academic_management_system",
            port=3306,
            cursorclass=pymysql.cursors.DictCursor
        )

        print("✅ Connected to MySQL")
        break

    except Exception as e:
        print(f"⏳ Waiting for MySQL... ({i+1}/15)")
        time.sleep(2)

if connection is None:
    raise Exception("❌ Could not connect to MySQL after multiple attempts.")

cursor = connection.cursor()