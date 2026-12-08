import json
import random
from pathlib import Path


class RequestGenerator:

    def __init__(self, config):
        self.config = config
        self.seed = config["simulation"]["random_seed"]
        self.requests = []

    def generate_requests(self):
        rng = random.Random(self.seed)

        building = self.config["building"]
        settings = self.config["requests"]

        min_floor = building["min_floor"]
        max_floor = building["max_floor"]
        duration = self.config["simulation"]["duration"]

        time = 0
        self.requests = []

        for i in range(settings["count"]):

            time += rng.randint(
                settings["min_interval"],
                settings["max_interval"]
            )

            if time > duration:
                break

            source = rng.randint(min_floor, max_floor)
            target = rng.randint(min_floor, max_floor)

            while source == target:
                target = rng.randint(min_floor, max_floor)

            request = {
                "request_id": i + 1,
                "time": time,
                "src": source,
                "target": target
            }

            self.requests.append(request)

        return self.requests

    def save_requests(self, filename):
        path = Path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w") as file:
            json.dump(self.requests, file, indent=4)


if __name__ == "__main__":

    root = Path(__file__).resolve().parent.parent

    with open(root / "config/simulation.json") as file:
        config = json.load(file)

    generator = RequestGenerator(config)
    requests = generator.generate_requests()

    generator.save_requests(root / "data/requests.json")

    print("Requests generated:", len(requests))
