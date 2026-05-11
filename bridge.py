import serial
import mysql.connector

print("Program started...")

# =========================
# MYSQL CONNECTION (FIXED)
# =========================
try:
    print("Connecting to MySQL...")

    db = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="",
        database="arduino_db",
        connection_timeout=5
    )

    cursor = db.cursor()

    print("Connected to MySQL database")

except Exception as e:
    print("❌ Database Error:")
    print(e)
    input("Press Enter to exit...")
    exit()

# =========================
# ARDUINO CONNECTION
# =========================
try:
    print("Connecting to Arduino...")

    ser = serial.Serial('COM3', 9600, timeout=1)

    print("Connected to Arduino")

except Exception as e:
    print("❌ Arduino Error:")
    print(e)
    input("Press Enter to exit...")
    exit()

# =========================
# LOOP
# =========================
print("Starting data loop...")

while True:

    try:
        data = ser.readline().decode(errors='ignore').strip()

        if data:
            print("Received:", data)

            parts = data.split("&")

            distance = None
            red = None
            green = None

            for item in parts:

                if item.startswith("distance="):
                    distance = float(item.split("=")[1])

                elif item.startswith("Red="):
                    red = int(item.split("=")[1])

                elif item.startswith("Green="):
                    green = int(item.split("=")[1])

            # Only insert if values are valid
            if distance is not None and red is not None and green is not None:

                sql = """
                INSERT INTO sensor_data (distance, red, green)
                VALUES (%s, %s, %s)
                """

                cursor.execute(sql, (distance, red, green))
                db.commit()

                print("Stored in database")

            else:
                print("⚠️ Invalid data skipped")

    except Exception as e:
        print("❌ Loop Error:", e)