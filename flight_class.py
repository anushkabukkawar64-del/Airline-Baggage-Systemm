class Flight:
    def __init__(self, flight_no, max_weight):
        self.flight_no = flight_no
        self.max_weight = max_weight
        self.baggage_list = []

    def add_baggage(self, baggage):
        self.baggage_list.append(baggage)

    def calculate_total_weight(self):
        return sum(b.weight for b in self.baggage_list)
