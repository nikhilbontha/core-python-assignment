BASE_FARE = 50
RATE_PER_KM = 10
def calculate_fare(distance):
    return BASE_FARE + (distance * RATE_PER_KM)
trips = [5, 10, 3]
total_fare = 0
for i in range(len(trips)):
    fare = calculate_fare(trips[i])
    total_fare += fare
    print("Trip", i + 1, ":", "$" + str(fare))
print("Total Fare:", "$" + str(total_fare))
