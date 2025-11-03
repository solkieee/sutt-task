import csv
import os
class Room:
    def __init__(self, room_no, building, capacity):
        self.room_no = room_no
        self.building = building
        self.capacity = capacity
        self.booked_hours = set()
    
    def bookhour(self, hour):
        if hour in self.booked_hours:
            raise Exception ("Room already booked.")
        else:
            self.booked_hours.add(hour)
            print("Booking confirmed.")

    def available(self, hour):
        return hour not in self.booked_hours

    def info(self):
        print(f"Room No: {self.room_no}\nBuilding: {self.building}\nCapacity: {self.capacity}\nBooked Hours: {sorted(self.booked_hours)}")
rooms={}

def load_rooms(filename='bookings.csv'):
    with open(filename, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            booked = row['booked_hours'].split(';') if row['booked_hours'] else []
            room = Room(row['room_no'], row['building'], row['capacity'], booked)
            rooms[room.room_no] = room

def save_rooms(filename='bookings.csv'):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['room_no', 'building', 'capacity', 'booked_hours'])
        for room in rooms.values():
            writer.writerow(room.to_csv_row())

def newroom (room_no, building, capacity):
    if room_no in rooms:
        raise Exception ("Room already exists.")
    else:
        rooms[room_no]=Room(room_no, building, capacity)
        print("Room added.")

def bookroom (room_no, hour):
    if room_no in rooms:
        if hour>=0 and hour<=23:
            rooms[room_no].bookhour(room_no, hour)
        else:
            print("Invalid hour.")
    else:
        raise Exception ("Room doesn't exist.")

def find_rooms(building=None, min_capacity=None, free_hour=None):
    results = []
    for room in rooms.values():
        if building and room.building != building:
            continue
        if min_capacity and room.capacity < min_capacity:
            continue
        if free_hour is not None and not room.available(free_hour):
            continue
        results.append(room)
    if not results:
        print("No rooms found.")
    else:
        print(f"{len(results)} rooms found:")
        for room in results:
            print(f"{room.room_no} ({room.building}, Capacity: {room.capacity}) \n")

