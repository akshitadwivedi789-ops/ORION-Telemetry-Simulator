from telemetry import Telemetry
from telemetry import parse_packet
import csv
import time
import matplotlib.pyplot as plt
import sqlite3


connection = sqlite3.connect("orion.db")
cursor = connection.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS telemetry (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mission TEXT,
    timestamp INTEGER,
    altitude REAL,
    velocity REAL,
    acceleration REAL,
    temperature REAL,
    pressure REAL,
    fuel REAL,
    battery REAL,
    stage TEXT
)
""")

connection.commit()



stages = ["PRELAUNCH", "LAUNCH", "ASCENT", "COAST", "DESCENT", "LANDED"]


class Rocket:
    def __init__(self):
        self.timestamp = 0
        self.altitude = 0.0
        self.velocity = 0.0
        self.acceleration = 0.00
        self.temperature = 20.00
        self.pressure = 101.3
        self.fuel = 100
        self.battery = 100
        self.stage = stages[0]

  

    def update(self):
        self.timestamp += 1
        self.temperature += 1
        self.pressure -= 0.8
        self.fuel -= 0.5
        self.battery -= 0.1

        if self.timestamp > 0 and self.timestamp <= 5:
            self.acceleration += 5
            self.velocity += self.acceleration
            self.altitude += self.velocity
            self.stage = stages[1]

        elif self.timestamp > 5 and self.timestamp <= 10:
            self.acceleration += 2
            self.velocity += self.acceleration
            self.altitude += self.velocity
            self.stage = stages[2]

        elif self.timestamp > 10 and self.timestamp <= 15:
            self.acceleration = 0
            self.velocity += self.acceleration
            self.altitude += self.velocity

        elif self.timestamp > 15:
            self.acceleration -= 5
            self.velocity += self.acceleration
            self.altitude += self.velocity

        if self.acceleration == 0:
            self.stage = stages[3]

        if self.velocity < 0 and self.altitude < 0:
            self.stage = stages[5]
            self.altitude = 0
            self.velocity = 0
            self.acceleration = 0

        elif self.velocity < 0:
            self.stage = stages[4]

        
        print(str(self.timestamp) + "s" ,"|","Vel: ", self.velocity , "| Alt: " , self.altitude , "| Acc: " , self.acceleration , "| Temp: " , self.temperature , "| Pres: " , round(self.pressure, 2) , "| Fuel: " , self.fuel , "| Bat: " , round(self.battery, 2), "| Stage: " , self.stage)


    def data_convert(self):
        data="ORION"
        data= data + "," + str(self.timestamp)
        data= data + "," + str(self.altitude)
        data= data + "," + str(self.velocity)
        data= data + "," + str(self.acceleration)
        data= data + "," + str(self.temperature)
        data= data + "," + str(self.pressure)
        data= data + "," + str(self.fuel)
        data= data + "," + str(self.battery)
        data= data + "," + str(self.stage)
       
        # print(data)
        telemetry = parse_packet(data)
        return telemetry

    def current_stage(self):
        print(self.stage)
        

class Log:
    def __init__(self):
        self.records = []


    def add_data(self, telemetry):
        self.records.append(telemetry)
        with open ("orion_data.csv", "a+", newline="") as file:
            file.seek(0)
            readline1 = file.readline()
            writer = csv.writer(file)
            if readline1 == "":
                writer.writerow([
                        "mission",
                        "timestamp",
                        "altitude",
                        "velocity",
                        "acceleration",
                        "temperature",
                        "pressure",
                        "fuel",
                        "battery",
                        "stage"
                    ])
                
            writer.writerow([
                        telemetry.mission,
                        telemetry.timestamp,
                        telemetry.altitude,
                        telemetry.velocity,
                        telemetry.acceleration,
                        telemetry.temperature,
                        telemetry.pressure,
                        telemetry.fuel,
                        telemetry.battery,
                        telemetry.stage
                ])

    def load_current_data(self):
        print(self.records)


    def show_data(self):
        # print(self.records)
        with open ("orion_data.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                row = ",".join(row)
                data = row
                if "mission" not in row:
                    data = parse_packet(row)
                print(data)

    def get_alt_data(self):
        altitude_data = []
        with open ("orion_data.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if "mission" not in row: 
                    ad = float(row[2])
                    altitude_data.append(ad)
        
        return altitude_data

    def get_time_data(self):
        timestamp_data = []
        with open ("orion_data.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if "mission" not in row: 
                    time = float(row[1])
                    timestamp_data.append(time)
                
        return timestamp_data
    
    def get_vel_data(self):
        velocity_data = []
        with open ("orion_data.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if "mission" not in row: 
                    vel = float(row[3])
                    velocity_data.append(vel)
                
        return velocity_data
    
    def get_acc_data(self):
        acceleration_data = []
        with open ("orion_data.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if "mission" not in row: 
                    acc = float(row[4])
                    acceleration_data.append(acc)
                
        return acceleration_data

# SQL DATABASE 
    def add_to_database(self, telemetry):
        cursor.execute("""
            INSERT INTO telemetry (
                mission, timestamp, altitude, velocity, 
                acceleration, temperature, pressure, fuel, battery, stage
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            telemetry.mission,
            telemetry.timestamp,
            telemetry.altitude,
            telemetry.velocity,
            telemetry.acceleration,
            telemetry.temperature,
            telemetry.pressure,
            telemetry.fuel,
            telemetry.battery,
            telemetry.stage
        ))
        connection.commit()

    def get_alt_database(self):
        cursor.execute("SELECT altitude FROM telemetry")
        return [row[0] for row in cursor.fetchall()]





    


rocket = Rocket()
log = Log()


rocket.current_stage()

for i in range(0, 35):
    telemetry = rocket.data_convert()
    rocket.update() 
    log.add_data(telemetry) # add data to csv file
    log.add_to_database(telemetry) # add data to database
    time.sleep(0.5)
    # print(telemetry)


rocket.current_stage()





altitude_data = log.get_alt_data()
# print(altitude_data)

timestamp_data = log.get_time_data()
# print(timestamp_data)

velocity_data = log.get_vel_data()
# print(velocity_data)


acceleration_data = log.get_acc_data()
# print(acceleration_data)


# gadb = log.get_alt_database()
# print(gadb)





#GRAPHS
# plt.plot(timestamp_data, altitude_data)
# plt.show()

# plt.plot(timestamp_data, velocity_data)
# plt.show()


# plt.plot(timestamp_data, acceleration_data)
# plt.show()



# log.show_data()
# log.load_current_data()




print("--TERMINAL---")
while True:
    user = input(">>>")
    if user.lower() == "exit":
        break
    elif user.lower() == "sql":
        print("---SQL---")
        while True:
            user_query = input(">>>SQL:")
            if user_query.lower() == "exit":
                break
            try:
                cursor.execute(user_query)
                connection.commit()
                print(cursor.fetchall())
                print("Query executed successfully.\n")
            except sqlite3.Error as e:
                print(f"An error occurred: {e}\n")

    elif user.lower() == "graph":
        altitude_data = log.get_alt_data()
        # print(altitude_data)
        timestamp_data = log.get_time_data()
        # print(timestamp_data)
        velocity_data = log.get_vel_data()
        # print(velocity_data)
        acceleration_data = log.get_acc_data()
        # print(acceleration_data)
        plt.plot(timestamp_data, altitude_data, label="Altitude")
        plt.plot(timestamp_data, velocity_data, label="Velocity")
        plt.plot(timestamp_data, acceleration_data, label="Acceleration")
        plt.xlabel("Time (s)")
        plt.ylabel("Value")
        plt.title("ORION Flight Telemetry")
        plt.legend()
        plt.grid(True)
        plt.show()
        

connection.close()

            


#TRAJECTORY
# 0–5s     engine thrusting hard    → acceleration +5
# 5–10s    engine throttling down   → acceleration +2
# 10–15s   engine off               → acceleration 0
# 15s+     gravity wins             → acceleration -5


