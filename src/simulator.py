import json
from pathlib import Path

from building import Building
from allocator import Allocator
from request import Request


class Simulator:

    def __init__(self, config, requests, allocator=None):

        self.config = config
        self.building = Building(config)

        self.time_step = config["simulation"]["time_step"]
        self.duration = config["simulation"]["duration"]

        if self.time_step <= 0:
            raise ValueError("Invalid time step")

        self.allocator = (
            allocator if allocator is not None
            else Allocator(self.time_step)
        )

        self.current_time = 0
        self.completed_requests = []
        self.pending_requests = []
        self.next_request = 0

        self.requests = []

        for item in requests:

            request = Request(
                item["request_id"],
                item["time"],
                item["src"],
                item["target"]
            )

            self.requests.append(request)

        self.requests.sort(key=lambda r: r.time)

    def process_requests(self):

        while self.next_request < len(self.requests):

            request = self.requests[self.next_request]

            if request.time > self.current_time:
                break

            self.pending_requests.append(request)
            self.next_request += 1

        remaining = []

        for request in self.pending_requests:

            elevator_id, schedule = (
                self.allocator.select_elevator(
                    self.building.get_elevators(),
                    request,
                    self.current_time
                )
            )

            if elevator_id is None:
                remaining.append(request)
                continue

            self.building.assign_request(
                request, elevator_id, schedule
            )

        self.pending_requests = remaining

    def step(self):

        if self.is_finished():
            return

        self.process_requests()

        completed = self.building.update(
            self.current_time,
            self.time_step
        )

        self.completed_requests.extend(completed)

        self.current_time += self.time_step

    def is_finished(self):

        return (
            len(self.completed_requests) ==
            len(self.requests)
        )

    def run(self):

        max_time = self.duration + 86400

        while not self.is_finished():

            if self.current_time >= max_time:
                raise RuntimeError("Simulation time limit reached")

            self.step()

        return self.calculate_statistics()

    def calculate_statistics(self):

        count = len(self.completed_requests)

        total_waiting = sum(
            r.get_waiting_time()
            for r in self.completed_requests
        )

        total_ride = sum(
            r.get_ride_time()
            for r in self.completed_requests
        )

        total_time = total_waiting + total_ride

        return {
            "total_requests": len(self.requests),
            "completed_requests": count,
            "total_waiting_time": total_waiting,
            "total_ride_time": total_ride,
            "total_travel_time": total_time,
            "average_waiting_time":
                total_waiting / count if count else 0,
            "average_travel_time":
                total_time / count if count else 0,
            "total_stops":
                len(self.building.get_stop_log()),
            "simulation_time": self.current_time
        }

    def export_results(self, filename):

        events = []

        for request in self.requests:

            event = request.to_dict()
            event["event"] = "request"
            events.append(event)

        for stop in self.building.get_stop_log():

            event = dict(stop)
            event["event"] = "stop"
            events.append(event)

        events.sort(key=lambda event: event["time"])

        path = Path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w") as file:
            json.dump(events, file, indent=4)
