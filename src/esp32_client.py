import socket
import json


class ESP32Client:

    def __init__(self, ip_address, port=8080,
                 time_step=1):

        self.ip_address = ip_address
        self.port = port
        self.time_step = time_step

    def send_request(self, payload):

        message = json.dumps(payload) + "\n"

        with socket.create_connection(
            (self.ip_address, self.port),
            timeout=10
        ) as connection:

            connection.sendall(message.encode("utf-8"))

            with connection.makefile("rb") as file:
                response = file.readline()

            if not response:
                raise ConnectionError("No ESP32 response")

            return json.loads(response.decode("utf-8"))

    def select_elevator(self, elevators, request, time):

        states = []

        for elevator in elevators:

            state = {
                "id": elevator.elevator_id,
                "floor": elevator.current_floor,
                "capacity": elevator.capacity,
                "speed": elevator.speed,
                "door_time": elevator.door_time,
                "door_timer": elevator.door_timer,
                "passengers": [
                    r.request_id
                    for r in elevator.passengers
                ],
                "stops": [
                    [floor, action, r.request_id]
                    for floor, action, r in elevator.stops
                ]
            }

            states.append(state)

        payload = {
            "current_time": time,
            "time_step": self.time_step,
            "request": {
                "id": request.request_id,
                "time": request.time,
                "src": request.source,
                "target": request.target
            },
            "elevators": states
        }

        result = self.send_request(payload)

        if "error" in result:
            raise RuntimeError(result["error"])

        elevator_id = result["elevator_id"]

        if elevator_id is None:
            return None, None

        for elevator in elevators:

            if elevator.elevator_id == elevator_id:

                schedule = list(elevator.stops)

                i = result["pickup_index"]
                j = result["dropoff_index"]

                if not (0 <= i <= len(schedule)
                        and i < j <= len(schedule) + 1):
                    raise ValueError("Invalid schedule")

                schedule.insert(
                    i, (request.source, "pickup", request)
                )

                schedule.insert(
                    j, (request.target, "dropoff", request)
                )

                return elevator_id, schedule

        raise ValueError("Invalid elevator ID")
