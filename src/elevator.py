class Elevator:

    def __init__(self, elevator_id, floor,
                 capacity, speed, door_time):

        self.elevator_id = elevator_id
        self.current_floor = floor
        self.capacity = capacity
        self.speed = speed
        self.door_time = door_time

        self.direction = 0
        self.passengers = []
        self.stops = []
        self.door_timer = 0
        self.stop_log = []

    def is_full(self):
        return len(self.passengers) >= self.capacity

    def add_request(self, request, schedule=None):

        request.assign(self.elevator_id)

        if schedule is not None:
            self.stops = list(schedule)
        else:
            self.stops.append(
                (request.source, "pickup", request)
            )
            self.stops.append(
                (request.target, "dropoff", request)
            )

    def move(self, time_step=1):

        if not self.stops:
            self.direction = 0
            return

        target = self.stops[0][0]
        distance = target - self.current_floor

        if distance > 0:
            self.direction = 1
        elif distance < 0:
            self.direction = -1
        else:
            self.direction = 0
            return

        step = min(abs(distance),
                   self.speed * time_step)

        self.current_floor += self.direction * step

    def process_stop(self, time):

        completed = []

        if not self.stops:
            return completed

        floor = self.stops[0][0]

        if self.current_floor != floor:
            return completed

        while self.stops and self.stops[0][0] == floor:

            floor, action, request = self.stops[0]

            if action == "pickup":

                if self.is_full():
                    raise RuntimeError("Capacity exceeded")

                request.pickup(time)
                self.passengers.append(request)

            elif action == "dropoff":

                self.passengers.remove(request)
                request.complete(time)
                completed.append(request)

            self.stops.pop(0)

        self.stop_log.append({
            "time": time,
            "floor": floor,
            "elevator_id": self.elevator_id
        })

        self.door_timer = self.door_time
        self.direction = 0

        return completed

    def update(self, time, time_step=1):

        if self.door_timer > 0:
            self.door_timer = max(
                0, self.door_timer - time_step
            )
            return []

        if not self.stops:
            self.direction = 0
            return []

        if self.current_floor == self.stops[0][0]:
            return self.process_stop(time)

        self.move(time_step)

        if self.current_floor == self.stops[0][0]:
            return self.process_stop(time + time_step)

        return []

    def get_status(self):

        return {
            "elevator_id": self.elevator_id,
            "current_floor": self.current_floor,
            "direction": self.direction,
            "capacity": self.capacity,
            "passengers": len(self.passengers),
            "door_timer": self.door_timer,
            "stops": [stop[0] for stop in self.stops]
        }
