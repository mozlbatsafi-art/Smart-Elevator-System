
import unittest
import json
from pathlib import Path

from request import Request
from request_generator import RequestGenerator
from simulator import Simulator
from elevator import Elevator
from allocator import Allocator
from building import Building


class TestSimulator(unittest.TestCase):

    def setUp(self):
        root = Path(__file__).resolve().parent.parent

        with open(root / "config/simulation.json") as file:
            self.config = json.load(file)

    def test_request(self):
        request = Request(1, 10, 0, 5)
        request.pickup(15)
        request.complete(23)

        self.assertEqual(request.get_waiting_time(), 5)
        self.assertEqual(request.get_ride_time(), 8)
        self.assertEqual(request.get_total_time(), 13)

    def test_generator(self):
        generator = RequestGenerator(self.config)
        requests = generator.generate_requests()

        self.assertEqual(len(requests), 100)

        for request in requests:
            self.assertNotEqual(
                request["src"], request["target"]
            )
            self.assertTrue(0 <= request["src"] <= 9)
            self.assertTrue(0 <= request["target"] <= 9)

        self.assertEqual(
            requests, generator.generate_requests()
        )

    def test_building(self):
        building = Building(self.config)

        self.assertEqual(len(building.elevators), 3)
        self.assertTrue(building.is_valid_floor(5))
        self.assertFalse(building.is_valid_floor(10))

    def test_capacity(self):
        elevator = Elevator(1, 0, 1, 1, 3)
        allocator = Allocator()

        first = Request(1, 0, 0, 5)
        second = Request(2, 0, 0, 6)

        schedule = [
            (0, "pickup", first),
            (0, "pickup", second),
            (5, "dropoff", first),
            (6, "dropoff", second)
        ]

        result = allocator.simulate_schedule(
            elevator, schedule, 0
        )

        self.assertIsNone(result)

    def test_allocation(self):
        building = Building(self.config)
        allocator = Allocator()
        request = Request(1, 0, 0, 2)

        elevator_id, schedule = allocator.select_elevator(
            building.get_elevators(), request, 0
        )

        self.assertEqual(elevator_id, 1)
        self.assertIsNotNone(schedule)

    def test_complete_simulation(self):
        generator = RequestGenerator(self.config)
        requests = generator.generate_requests()

        simulator = Simulator(self.config, requests)
        stats = simulator.run()

        self.assertEqual(stats["completed_requests"], 100)

        for request in simulator.requests:
            self.assertIsNotNone(request.elevator_id)
            self.assertGreaterEqual(
                request.pickup_time, request.time
            )
            self.assertGreaterEqual(
                request.arrival_time, request.pickup_time
            )


if __name__ == "__main__":
    unittest.main()
