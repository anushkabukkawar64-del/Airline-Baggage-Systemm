class Baggage:
    def __init__(self, tag_id, passenger_ticket, weight, dimensions, status):
        self.tag_id = tag_id
        self.passenger_ticket = passenger_ticket
        self.weight = weight
        self.dimensions = dimensions
        self.status = status

    def update_status(self, new_status):
        self.status = new_status

    def to_list(self):
        return [
            self.tag_id,
            self.passenger_ticket,
            self.weight,
            self.dimensions,
            self.status
        ]
