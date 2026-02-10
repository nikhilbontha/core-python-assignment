def book_seat(seat, booked_seats):
    if seat in booked_seats:
        print("Seat already booked")
    else:
        booked_seats.append(seat)
def cancel_seat(seat, booked_seats):
    if seat in booked_seats:
        booked_seats.remove(seat)
    else:
        print("Seat not booked yet")
total_seats = 10
booked_seats = [2, 5, 7]
book_seat(3, booked_seats)
cancel_seat(5, booked_seats)
available_seats = []
for seat in range(1, total_seats + 1):
    if seat not in booked_seats:
        available_seats.append(seat)
print("Available seats:", available_seats)
