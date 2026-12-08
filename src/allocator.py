import math


class Allocator:

    def __init__(self, time_step=1):
        self.time_step = time_step

    def rounded_time(self, duration):
        return math.ceil(
            duration / self.time_step
        ) * self.time_step

    def simulate_schedule(self, elevator, schedule, time):

        floor = elevator.current_floor
        onboard = {
            r.request_id for r in elevator.passengers
        }

        time += self.rounded_time(elevator.door_timer)

        arrivals = {}
        index = 0

        while index < len(schedule):

            next_floor = schedule[index][0]

            travel_time = self.rounded_time(
                abs(next_floor - floor) / elevator.speed
            )

            time += travel_time
            floor = next_floor

            while index < len(schedule):

                stop_floor, action, request = schedule[index]

                if stop_floor != floor:
                    break

                rid = request.request_id

                if action == "pickup":

                    if len(onboard) >= elevator.capacity:
                        return None

                    if rid in onboard or rid in arrivals:
                        return None

                    onboard.add(rid)

                elif action == "dropoff":

                    if rid not in onboard:
                        return None

                    onboard.remove(rid)
                    arrivals[rid] = time

                index += 1

            if travel_time == 0:
                time += self.time_step

            time += self.rounded_time(elevator.door_time)

        if onboard:
            return None

        return arrivals

    def calculate_cost(self, elevator, request,
                       time, schedule, baseline):

        arrivals = self.simulate_schedule(
            elevator, schedule, time
        )

        if arrivals is None:
            return float("inf")

        total_time = (
            arrivals[request.request_id] - request.time
        )

        additional_delay = 0

        for rid in baseline:

            additional_delay += (
                arrivals[rid] - baseline[rid]
            )

        return total_time + additional_delay

    def select_elevator(self, elevators, request, time):

        best_cost = float("inf")
        best_elevator = None
        best_schedule = None

        for elevator in sorted(
            elevators, key=lambda e: e.elevator_id
        ):

            original = list(elevator.stops)

            baseline = self.simulate_schedule(
                elevator, original, time
            )

            if baseline is None:
                continue

            n = len(original)

            for i in range(n + 1):

                for j in range(i + 1, n + 2):

                    schedule = original.copy()

                    schedule.insert(
                        i, (request.source, "pickup", request)
                    )

                    schedule.insert(
                        j, (request.target, "dropoff", request)
                    )

                    cost = self.calculate_cost(
                        elevator, request, time,
                        schedule, baseline
                    )

                    if cost < best_cost:

                        best_cost = cost
                        best_elevator = elevator.elevator_id
                        best_schedule = schedule

        return best_elevator, best_schedule
