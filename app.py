import mysql.connector
from mysql.connector import errorcode

# Database configuration
db_config = {
    "host": "localhost",
    "user": "root",
    "password": "Vuyolwethu@04",
}

# Connect to MySQL server
try:
    db = mysql.connector.connect(**db_config)
    cursor = db.cursor()
    print("Connected to MySQL server.")
except mysql.connector.Error as err:
    print(f"Error: {err}")
    exit()

# Create database if it doesn't exist
cursor.execute("CREATE DATABASE IF NOT EXISTS bus_tracker")
cursor.execute("USE bus_tracker")

# Drop tables if they exist (for clean setup)
cursor.execute("DROP TABLE IF EXISTS bus_assignments")
cursor.execute("DROP TABLE IF EXISTS buses")
cursor.execute("DROP TABLE IF EXISTS residences")

# Create tables
cursor.execute("""
CREATE TABLE buses (
    bus_id INT AUTO_INCREMENT PRIMARY KEY,
    bus_number VARCHAR(20) NOT NULL,
    driver_name VARCHAR(100) NOT NULL
)
""")

cursor.execute("""
CREATE TABLE residences (
    residence_id INT AUTO_INCREMENT PRIMARY KEY,
    residence_name VARCHAR(100) NOT NULL,
    location VARCHAR(100) NOT NULL
)
""")

cursor.execute("""
CREATE TABLE bus_assignments (
    assignment_id INT AUTO_INCREMENT PRIMARY KEY,
    bus_id INT NOT NULL,
    residence_id INT NOT NULL,
    departure_time TIME NOT NULL,
    FOREIGN KEY (bus_id) REFERENCES buses(bus_id) ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (residence_id) REFERENCES residences(residence_id) ON DELETE CASCADE ON UPDATE CASCADE
)
""")

# Insert sample data
cursor.executemany("""
INSERT INTO buses (bus_number, driver_name) VALUES (%s, %s)
""", [
    ("BUS01", "Mr Dlamini"),
    ("BUS02", "Mr Khumalo")
])

cursor.executemany("""
INSERT INTO residences (residence_name, location) VALUES (%s, %s)
""", [
    ("ML Sultan Residence", "Umlazi"),
    ("KwaMnyandu Residence", "Umlazi")
])

cursor.executemany("""
INSERT INTO bus_assignments (bus_id, residence_id, departure_time) VALUES (%s, %s, %s)
""", [
    (1, 1, "07:00:00"),
    (2, 2, "07:15:00")
])

db.commit()  # Save changes

# Fetch and display bus assignments
cursor.execute("""
SELECT 
    b.bus_number, 
    b.driver_name, 
    r.residence_name, 
    r.location, 
    ba.departure_time
FROM bus_assignments ba
JOIN buses b ON ba.bus_id = b.bus_id
JOIN residences r ON ba.residence_id = r.residence_id
""")

assignments = cursor.fetchall()

print("\nBus Assignments:")
for bus_number, driver_name, residence_name, location, departure_time in assignments:
    print(f"Bus: {bus_number} (Driver: {driver_name}) → Residence: {residence_name} ({location}) at {departure_time}")

# Close cursor and connection
cursor.close()
db.close()