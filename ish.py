import serial
import mysql.connector
import time

print("Program started...")

# Arduino connection
ser = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="arduino_db"
)

cursor = db.cursor()

print("Connected to DB")

while True:
    try:
        data = ser.readline().decode(errors='ignore').strip()

        if data:
            print("Received:", data)

            parts = data.split("&")

            distance = float(parts[0].split("=")[1])
            red = int(parts[1].split("=")[1])
            green = int(parts[2].split("=")[1])

            sql = """
            INSERT INTO sensor_data (distance, red, green)
            VALUES (%s, %s, %s)
            """

            values = (distance, red, green)

            cursor.execute(sql, values)
            db.commit()

            print("Saved to database ✔")

    except Exception as e:
        print("Error:", e)