import csv
import json
from baggage_class import Baggage
from flight_class import Flight
# Weight validation decorator
def weight_validator(func):
    def wrapper(flight, baggage):
        if flight.calculate_total_weight() + baggage.weight > flight.max_weight:
            print("Weight limit exceeded!")
            return
        return func(flight, baggage)
    return wrapper

# Lambda for overweight fee
overweight_fee = lambda w: w * 50 if w > 15 else 0

# Load flight data
with open("flights.json", "r") as f:
    flight_data = json.load(f)

flight = Flight(flight_data["flight_no"], flight_data["max_weight"])

messages_printed = set()

@weight_validator
def add_baggage_to_flight(flight, baggage):
    flight.add_baggage(baggage)
    msg = "Baggage added successfully"
    if msg not in messages_printed:
        print(msg)
        messages_printed.add(msg)

# Read baggage data
baggage_objects = []
with open("baggage.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        bag = Baggage(row[0], row[1], float(row[2]), row[3], row[4])
        baggage_objects.append(bag)
        add_baggage_to_flight(flight, bag)

# List comprehension for missing bags
missing_bags = [b.tag_id for b in baggage_objects if b.status == "Missing"]
print("Missing Bags:", missing_bags)

# Fee calculation example
fees = [(b.tag_id, overweight_fee(b.weight)) for b in baggage_objects if overweight_fee(b.weight) > 0]
for tag_id, fee in fees:
    print(f"Tag {tag_id} Fee:", fee)