import json
import os

# -------------------------------
# Classes for Room and Reservation
# -------------------------------

class Room:
    def __init__(self, room_id, category, price, total_rooms):
        self.room_id = room_id
        self.category = category
        self.price = price
        self.total_rooms = total_rooms

class Reservation:
    def __init__(self, guest_name, room_id, days):
        self.guest_name = guest_name
        self.room_id = room_id
        self.days = days

# -------------------------------
# Hotel Management System
# -------------------------------

class HotelSystem:
    def __init__(self):
        self.rooms = []
        self.reservations = []
        self.load_data()

    # Add predefined rooms
    def setup_rooms(self):
        self.rooms = [
            Room(1, "Standard", 2000, 5),
            Room(2, "Deluxe", 3500, 3),
            Room(3, "Suite", 6000, 2)
        ]

    # Book a room
    def book_room(self):
        name = input("Enter your name: ")
        self.display_rooms()
        room_id = int(input("Enter room ID to book: "))
        days = int(input("Enter number of days: "))

        selected_room = next((r for r in self.rooms if r.room_id == room_id), None)

        if not selected_room:
            print("Invalid Room ID!")
            return

        # Count existing bookings for this room
        booked_count = sum(1 for r in self.reservations if r.room_id == room_id)
        if booked_count >= selected_room.total_rooms:
            print("Sorry! No rooms available in this category.")
            return

        reservation = Reservation(name, room_id, days)
        self.reservations.append(reservation)
        print(f"✅ Booking successful for {name} in {selected_room.category} room.")
        self.save_data()

    # View reservations
    def view_reservations(self):
        if not self.reservations:
            print("No reservations found.")
            return

        print("\n----- Current Reservations -----")
        for r in self.reservations:
            room = next((x for x in self.rooms if x.room_id == r.room_id), None)
            print(f"Guest: {r.guest_name} | Room: {room.category} | Days: {r.days}")
        print("--------------------------------\n")

    # Cancel a reservation
    def cancel_reservation(self):
        name = input("Enter guest name to cancel booking: ")
        before = len(self.reservations)
        self.reservations = [r for r in self.reservations if r.guest_name.lower() != name.lower()]
        after = len(self.reservations)

        if before == after:
            print("❌ No reservation found for that name.")
        else:
            print("✅ Reservation cancelled successfully.")
            self.save_data()

    # Display room details
    def display_rooms(self):
        print("\n----- Room Details -----")
        for r in self.rooms:
            booked = sum(1 for res in self.reservations if res.room_id == r.room_id)
            available = r.total_rooms - booked
            print(f"ID: {r.room_id} | {r.category} | Price: ₹{r.price} | Available: {available}")
        print("------------------------\n")

    # Save data to file
    def save_data(self):
        data = {
            "rooms": [r.__dict__ for r in self.rooms],
            "reservations": [r.__dict__ for r in self.reservations]
        }
        with open("hotel_data.json", "w") as f:
            json.dump(data, f)

    # Load data from file (if exists)
    def load_data(self):
        if os.path.exists("hotel_data.json"):
            with open("hotel_data.json", "r") as f:
                data = json.load(f)
                self.rooms = [Room(**r) for r in data.get("rooms", [])]
                self.reservations = [Reservation(**r) for r in data.get("reservations", [])]
        else:
            self.setup_rooms()

# -------------------------------
# Main Menu
# -------------------------------

def main():
    hotel = HotelSystem()

    while True:
        print("\n====== HOTEL RESERVATION MENU ======")
        print("1. View Rooms")
        print("2. Book Room")
        print("3. View Reservations")
        print("4. Cancel Reservation")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            hotel.display_rooms()
        elif choice == '2':
            hotel.book_room()
        elif choice == '3':
            hotel.view_reservations()
        elif choice == '4':
            hotel.cancel_reservation()
        elif choice == '5':
            print("Thank you for using Hotel Reservation System!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
