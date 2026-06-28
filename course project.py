"""
===================================================================
                       🚀 NEXT STEPS / TODO LIST 🚀
===================================================================

1. DATA TRACKING
   [ ] Create an empty list to hold active booking dictionaries.
   [ ] Create a master dictionary of available rooms (number, type, price).

2. DISPLAY FUNCTIONALITY
   [ ] Write a function to loop through and print all available rooms.

3. BOOKING LOGIC
   [ ] Write a booking function that:
       - Displays the rooms first.
       - Takes user input for room choice, name, and number of nights.
       - Validates that the room exists and nights are a valid number.
       - Calculates the total cost.
       - Generates a unique booking ID and saves everything to your list.

4. VIEWING & CANCELLATION
   [ ] Write a function to check if bookings exist and print them out.
   [ ] Write a cancellation function that searches your list by ID
       and removes the matching record.

5. THE APP LOOP
   [ ] Set up an infinite loop (`while True`) to display a 5-option menu.
   [ ] Connect options 1-4 to your functions.
   [ ] Use a `break` statement on option 5 to let the user exit.
"""

bookings = []
rooms = {
    "101":  {"type": "standard", "price": 100 },
    "201":  {"type": "delexue", "price":  200 },
    "301":  {"type": "delexue", "price":  300 },
}
def show_room():
    for room_num, details in rooms.items():
        print(f"Room {room_num}: {details["type"]}: {details["price"]}/night")

def book_room():
    show_room()
    room = input("Choose a room you like: ")
    if room not in rooms:
        print("Room is not in the list")
        return
    name = input("Enter your name: ")
    nights = input("Enter how many nights you want to stay: ")
    if not nights.isdigit():
        print("Invalid booking")
        return
    total = rooms[room]["price"] * int(nights)
    booking = {"id": len(bookings)+1, "name": name, "night": nights, "total": total}
    print(f"Booking Succesful! ID: {booking["id"]} | Name: {name} | Room: {room} | Night(s): {nights} | Totals: {total}")
book_room()
