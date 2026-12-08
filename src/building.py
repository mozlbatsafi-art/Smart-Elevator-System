from elevator import Elevator


class Building:

    def __init__(self, config):

        self.num_floors = config["building"]["num_floors"]
        self.min_floor = config["building"]["min_floor"]
        self.max_floor = config["building"]["max_floor"]

        self.elevators = []

        settings = config["elevators"]

        for i in range(settings["count"]):

            elevator = Elevator(
                elevator_id=i + 1,
                floor=settings["initial_floors"][i],
                capacity=settings["capacity"],
                speed=settings["speed_floors_per_second"],
                door_time=settings["door_time"]
            )

            self.add_elevator(elevator)

    def add_elevator(self, elevator):
        self.elevators.append(elevator)

    def get_elevators(self):
        return self.elevators

    def get_elevator(self, elevator_id):

        for elevator in self.elevators:
            if elevator.elevator_id == elevator_id:
                return elevator

        return None

    def assign_request(self, request,
                       elevator_id, schedule=None):

        elevator = self.get_elevator(elevator_id)

        if elevator is None:
            raise ValueError("Invalid elevator ID")

        if not self.is_valid_floor(request.source):
            raise ValueError("Invalid source floor")

        if not self.is_valid_floor(request.target):
            raise ValueError("Invalid target floor")

        if request.source == request.target:
            raise ValueError("Source equals target")

        elevator.add_request(request, schedule)

    def is_valid_floor(self, floor):
        return self.min_floor <= floor <= self.max_floor

    def update(self, time, time_step=1):

        completed = []

        for elevator in self.elevators:

            requests = elevator.update(time, time_step)
            completed.extend(requests)

        return completed

    def get_status(self):

        return [
            elevator.get_status()
            for elevator in self.elevators
        ]

    def get_stop_log(self):

        stops = []

        for elevator in self.elevators:
            stops.extend(elevator.stop_log)

        return sorted(stops, key=lambda stop: stop["time"])
