class Request:

    def __init__(self, request_id, time, source, target):
        self.request_id = request_id
        self.time = time
        self.source = source
        self.target = target

        self.elevator_id = None
        self.pickup_time = None
        self.arrival_time = None

    def assign(self, elevator_id):
        self.elevator_id = elevator_id

    def pickup(self, time):
        self.pickup_time = time

    def complete(self, time):
        self.arrival_time = time

    def get_waiting_time(self):
        if self.pickup_time is None:
            return None

        return self.pickup_time - self.time

    def get_ride_time(self):
        if self.arrival_time is None:
            return None

        return self.arrival_time - self.pickup_time

    def get_total_time(self):
        if self.arrival_time is None:
            return None

        return self.arrival_time - self.time

    def to_dict(self):
        return {
            "request_id": self.request_id,
            "time": self.time,
            "src": self.source,
            "target": self.target,
            "elevator_id": self.elevator_id,
            "pickup_time": self.pickup_time,
            "arrival_time": self.arrival_time,
            "total_time": self.get_total_time()
        }
