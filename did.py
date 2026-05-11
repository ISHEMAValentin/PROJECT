import serial
import mysql.connector
import time

print("Program started...")

# Arduino connection
ser = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2)

print("Arduino connected ✔")

# Database connection
try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="arduino_db"
    )

    cursor = db.cursor()

    print("Connected to DB ✔")

except Exception as e:
    print("DB Error:", e)