# import mysql.connector
# from faker import Faker
# import random
# from datetime import datetime, timedelta

# fake = Faker()

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="",
#     database="smart_city_source_db"
# )

# cursor = db.cursor()

# # -----------------------
# # CONFIG
# # -----------------------
# NUM_LOCATIONS = 200
# NUM_VEHICLES = 500
# NUM_SENSORS = 100
# NUM_TRAFFIC = 50000
# NUM_PARKING = 20000
# NUM_TRIPS = 10000

# afghan_cities = [
#     "Kabul", "Herat", "Mazar-i-Sharif",
#     "Kandahar", "Jalalabad", "Bamyan", "Ghazni"
# ]

# # -----------------------
# # UNIQUE PLATE GENERATOR
# # -----------------------
# used_plates = set()

# def generate_plate():
#     while True:
#         plate = fake.bothify(text="AF-####")
#         if plate not in used_plates:
#             used_plates.add(plate)
#             return plate

# # -----------------------
# # 1. LOCATIONS
# # -----------------------
# import random

# locations = []

# afghanistan_locations = {
#     "Kabul": {
#         "districts": ["District 1", "District 2", "Shahr-e Naw", "Dasht-e Barchi", "Karte 3"],
#         "streets": ["Wazir Akbar Khan", "Taimani", "Macroyan", "Airport Road", "Darul Aman"]
#     },
#     "Ghazni": {
#         "districts": ["District 1", "District 2", "Jaghori", "Giro", "Deh Yak"],
#         "streets": ["Ghazni Bazaar", "Qala-e Qazi", "Qala-e Ahmad Khan", "Old City Road"]
#     },
#     "Mazar-i-Sharif": {
#         "districts": ["District 1", "District 2", "District 3", "Balkh", "Sholgara"],
#         "streets": ["Blue Mosque Area", "Nawabad", "Khodja Sabz Posh", "Mazar Main Road"]
#     },
#     "Herat": {
#         "districts": ["District 1", "District 2", "Gozara", "Injil", "Kushk"],
#         "streets": ["Jebrael", "Guzargah", "Ariana", "Safi Street", "Airport Road"]
#     }
# }

# cities = list(afghanistan_locations.keys())

# # -------------------------------
# # 1. ساخت ترکیب پایه
# # -------------------------------
# base_combinations = []

# for city in cities:
#     for district in afghanistan_locations[city]["districts"]:
#         for street in afghanistan_locations[city]["streets"]:
#             base_combinations.append((city, district, street))

# # -------------------------------
# # 2. افزایش تنوع (خیلی مهم!)
# # -------------------------------
# expanded = []

# for city, district, street in base_combinations:
#     for i in range(5):  # هر ترکیب 5 نسخه
#         new_district = f"{district} Block {i+1}"
#         new_street = f"{street} Street {i+1}"
#         expanded.append((city, new_district, new_street))

# # -------------------------------
# # 3. shuffle
# # -------------------------------
# random.shuffle(expanded)

# # -------------------------------
# # 4. انتخاب 200 رکورد
# # -------------------------------
# selected = expanded[:200]

# # -------------------------------
# # 5. insert در دیتابیس
# # -------------------------------
# for city, district, street in selected:

#     cursor.execute("""
#         INSERT INTO locations
#         (city, district, area, street, latitude, longitude)
#         VALUES (%s,%s,%s,%s,%s,%s)
#     """, (
#         city,
#         district,
#         street,
#         street,
#         round(random.uniform(33.5, 36.8), 6),
#         round(random.uniform(62, 70), 6)
#     ))

#     locations.append(cursor.lastrowid)


# # -----------------------
# # 2. PLATE TYPES (STATIC)
# # -----------------------
# plate_types = []

# plate_data = [
#     ("Private", "الف", "PR", "White"),
#     ("Government", "ب", "GV", "Green"),
#     ("Taxi", "ج", "TX", "Yellow"),
#     ("Police", "د", "PL", "Blue"),
#     ("Diplomatic", "هـ", "DP", "Red")
# ]

# for item in plate_data:
#     cursor.execute("""
#         INSERT INTO platetype
#         (typename, persionletter, englishcode, platecolor)
#         VALUES (%s,%s,%s,%s)
#     """, item)

#     plate_types.append(cursor.lastrowid)

# # -----------------------
# # 3. VEHICLES
# # -----------------------
# vehicle_data = {
#     "Toyota": ["Corolla", "Camry", "Land Cruiser", "Hilux"],
#     "Honda": ["Civic", "Accord", "CR-V"],
#     "Hyundai": ["Elantra", "Sonata", "Tucson"],
#     "Kia": ["Sportage", "Sorento", "Rio"],
#     "Ford": ["Focus", "Ranger", "F-150"],
#     "Nissan": ["Sunny", "Altima", "Patrol"]
# }

# vehicle_types = ["Car", "Bus", "Truck", "Motorbike"]
# statuses = ["Active", "Suspended", "Expired"]

# vehicles = []

# brands = list(vehicle_data.keys())

# for _ in range(NUM_VEHICLES):
#     brand = random.choice(brands)
#     model = random.choice(vehicle_data[brand])

#     cursor.execute("""
#         INSERT INTO vehicles
#         (platenumber, platetypeid, vehicletype, brand, model, status)
#         VALUES (%s,%s,%s,%s,%s,%s)
#     """, (
#         generate_plate(),
#         random.choice(plate_types),
#         random.choice(vehicle_types),
#         brand,
#         model,
#         random.choice(statuses)
#     ))

#     vehicles.append(cursor.lastrowid)


# # -----------------------
# # 4. SENSORS
# # -----------------------
# sensors = []
# sensor_location_map = {}

# for _ in range(NUM_SENSORS):

#     loc_id = random.choice(locations)

#     cursor.execute("""
#         INSERT INTO sensors
#         (sensortype, locationid, statuse, instaldate)
#         VALUES (%s,%s,%s,%s)
#     """, (
#         random.choice(["CO2", "Traffic", "Speed", "Pollution"]),
#         loc_id,
#         random.choice(["Active", "Inactive", "Maintenance"]),
#         fake.date_time_between("-2y", "now")
#     ))

#     sid = cursor.lastrowid
#     sensors.append(sid)
#     sensor_location_map[sid] = loc_id

# # -----------------------
# # 5. PARKING LOTS
# # -----------------------
# parking_lots = []

# for i in range(50):

#     cursor.execute("""
#         INSERT INTO parking_lots
#         (location_id, name, capacity, type)
#         VALUES (%s,%s,%s,%s)
#     """, (
#         random.choice(locations),
#         f"{random.choice(afghan_cities)} Parking {i}",
#         random.randint(50, 600),
#         random.choice(["Public", "Private"])
#     ))

#     parking_lots.append(cursor.lastrowid)

# # -----------------------
# # 6. TRANSPORT ROUTES
# # -----------------------
# routes = []

# for _ in range(20):

#     cursor.execute("""
#         INSERT INTO transport_routes
#         (startpoint, endpoint, routenumber)
#         VALUES (%s,%s,%s)
#     """, (
#         random.choice(afghan_cities),
#         random.choice(afghan_cities),
#         f"R-{random.randint(100,999)}"
#     ))

#     routes.append(cursor.lastrowid)

# # -----------------------
# # 7. TRAFFIC EVENTS
# # -----------------------
# for _ in range(200):

#     start = fake.date_time_this_year()
#     end = start + timedelta(hours=random.randint(1, 6))

#     cursor.execute("""
#         INSERT INTO traffic_events
#         (location_id, eventtype, start_time, end_time, description)
#         VALUES (%s,%s,%s,%s,%s)
#     """, (
#         random.choice(locations),
#         random.choice(["Accident", "Traffic Jam", "Road Closed"]),
#         start,
#         end,
#         fake.sentence()
#     ))

# # -----------------------
# # 8. POLLUTION READINGS
# # -----------------------
# for _ in range(5000):

#     sid = random.choice(sensors)

#     cursor.execute("""
#         INSERT INTO pollution_readings
#         (sensor_id, location_id, timestamp, co2, pm2_5, no2)
#         VALUES (%s,%s,%s,%s,%s,%s)
#     """, (
#         sid,
#         sensor_location_map[sid],
#         fake.date_time_this_year(),
#         random.randint(200, 900),
#         random.randint(10, 200),
#         random.randint(5, 120)
#     ))

# # -----------------------
# # 9. TRAFFIC RECORDS
# # -----------------------
# for _ in range(NUM_TRAFFIC):

#     cursor.execute("""
#         INSERT INTO traffic_records
#         (vehiclid, sensorid, locationid, timestump, speed, direction)
#         VALUES (%s,%s,%s,%s,%s,%s)
#     """, (
#         random.choice(vehicles),
#         random.choice(sensors),
#         random.choice(locations),
#         fake.date_time_this_year(),
#         random.randint(20, 140),
#         random.choice(["North", "South", "East", "West"])
#     ))

# # -----------------------
# # 10. PARKING TRANSACTIONS
# # -----------------------
# for _ in range(NUM_PARKING):

#     entry = fake.date_time_this_year()
#     exit_time = entry + timedelta(hours=random.randint(1, 10))

#     cursor.execute("""
#         INSERT INTO parking_transactions
#         (parking_id, vehicle_id, entrytime, exittime)
#         VALUES (%s,%s,%s,%s)
#     """, (
#         random.choice(parking_lots),
#         random.choice(vehicles),
#         entry,
#         exit_time
#     ))

# # -----------------------
# # 11. TRANSPORT TRIPS
# # -----------------------
# for _ in range(NUM_TRIPS):

#     departure = fake.date_time_this_year()
#     arrival = departure + timedelta(hours=random.randint(1, 6))

#     cursor.execute("""
#         INSERT INTO transport_trips
#         (route_id, vehicle_id, departuretime, arrivaltime, delayminutes)
#         VALUES (%s,%s,%s,%s,%s)
#     """, (
#         random.choice(routes),
#         random.choice(vehicles),
#         departure,
#         arrival,
#         random.randint(0, 120)
#     ))

# # -----------------------
# # COMMIT
# # -----------------------
# db.commit()
# cursor.close()
# db.close()

# print("🇦🇫 Smart City Data Generated Successfully!")