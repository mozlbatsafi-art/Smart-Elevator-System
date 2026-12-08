import json
from pathlib import Path

from allocator import Allocator
from simulator import Simulator
from request_generator import RequestGenerator


class NearestAllocator(Allocator):

    def select_elevator(self, elevators, request, time):

        ordered = sorted(
            elevators,
            key=lambda e: (
                abs(e.current_floor - request.source),
                e.elevator_id
            )
        )

        for elevator in ordered:

            schedule = list(elevator.stops)

            schedule.append(
                (request.source, "pickup", request)
            )

            schedule.append(
                (request.target, "dropoff", request)
            )

            result = self.simulate_schedule(
                elevator, schedule, time
            )

            if result is not None:
                return elevator.elevator_id, schedule

        return None, None


def main():

    root = Path(__file__).resolve().parent.parent

    with open(root / "config/simulation.json") as file:
        config = json.load(file)

    generator = RequestGenerator(config)
    requests = generator.generate_requests()

    step = config["simulation"]["time_step"]

    smart = Simulator(
        config, requests, Allocator(step)
    )

    nearest = Simulator(
        config, requests, NearestAllocator(step)
    )

    smart_stats = smart.run()
    nearest_stats = nearest.run()

    smart_time = smart_stats["total_travel_time"]
    nearest_time = nearest_stats["total_travel_time"]

    improvement = (
        (nearest_time - smart_time) / nearest_time * 100
        if nearest_time else 0
    )

    print("ALGORITHM COMPARISON")
    print("-------------------------")
    print("Greedy total time:", smart_time)
    print("Nearest total time:", nearest_time)

    print("Greedy average:",
          smart_stats["average_travel_time"])

    print("Nearest average:",
          nearest_stats["average_travel_time"])

    print(f"Improvement: {improvement:.2f}%")

    results = {
        "greedy": smart_stats,
        "nearest": nearest_stats,
        "improvement_percent": improvement
    }

    output = root / "output"
    output.mkdir(exist_ok=True)

    with open(output / "comparison.json", "w") as file:
        json.dump(results, file, indent=4)


if __name__ == "__main__":
    main()
