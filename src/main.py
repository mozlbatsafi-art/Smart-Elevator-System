import json
import argparse
from pathlib import Path

from request_generator import RequestGenerator
from simulator import Simulator


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run without graphical interface"
    )

    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent

    config_path = root / "config/simulation.json"

    with open(config_path) as file:
        config = json.load(file)

    generator = RequestGenerator(config)

    requests = generator.generate_requests()

    generator.save_requests(
        root / "data/requests.json"
    )

    simulator = Simulator(config, requests)

    if args.headless:
        simulator.run()

    else:
        from gui import GUI

        gui = GUI(simulator)
        gui.run()

    if not simulator.is_finished():
        print("Simulation was not completed.")
        return

    stats = simulator.calculate_statistics()

    simulator.export_results(
        root / "output/results.json"
    )

    with open(
        root / "output/statistics.json", "w"
    ) as file:
        json.dump(stats, file, indent=4)

    print("\nSimulation completed!")
    print("--------------------------")

    for key, value in stats.items():

        if isinstance(value, float):
            print(f"{key}: {value:.2f}")
        else:
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
