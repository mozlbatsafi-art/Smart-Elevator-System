# Smart Elevator System

## Introduction to Software Engineering
### Assignment 3 - Ariel University

## Project Overview

This project implements a smart elevator allocation
system that minimizes the total passenger travel time
from the request time to the destination floor.

The system includes a Python simulator, a graphical
user interface, a greedy optimization algorithm,
automated testing and ESP32 WiFi integration code.

## Main Features

- Object-Oriented Programming (OOP)
- Smart elevator allocation
- Real-time simulation
- Automatic passenger request generation
- Graphical User Interface
- JSON configuration and output
- Automated software testing
- Algorithm performance comparison
- ESP32 WiFi communication

## System Configuration

- Floors: 10
- Elevators: 3
- Capacity: 8 passengers per elevator
- Passenger requests: 100
- Elevator speed: 1 floor per second
- Door time: 3 seconds

## Optimization Algorithm

The system uses a Greedy Cost-Based Algorithm.

The cost function considers pickup time, ride time
and additional delay for existing passengers.

The algorithm selects the elevator and schedule
with the lowest estimated total cost.

## Project Structure

- docs/ - System design and testing documentation
- config/ - Simulation configuration
- src/ - Python source code
- data/ - Generated passenger requests
- output/ - Simulation and benchmark results
- esp32/ - MicroPython firmware

## Requirements

- Python 3
- Tkinter for the graphical interface
- ESP32 with MicroPython for hardware mode

A recent Python distribution with a modern version
of Tk is recommended for macOS.

## Running the Project

Run the graphical simulation:

    python3 src/main.py

Run without a graphical interface:

    python3 src/main.py --headless

Run automated tests:

    python3 src/test_simulator.py -v

Compare allocation algorithms:

    python3 src/benchmark.py

## Testing Results

All 6 automated tests passed.

All 100 passenger requests were completed
successfully in the tested configuration.

## Performance Results

| Metric | Greedy | Nearest Elevator |
|---|---:|---:|
| Total travel time | 878 s | 940 s |
| Average travel time | 8.78 s | 9.40 s |

Performance improvement: 6.60%

Total passenger time saved: 62 seconds.

These results apply to the tested configuration
and generated request sequence.

## ESP32 Integration

The ESP32 implementation uses MicroPython,
TCP sockets, WiFi and JSON communication.

Run the simulator in ESP32 mode:

    python3 src/main.py --esp32-ip ESP32_IP

The firmware and client code are provided.
Physical hardware testing is still pending.

## Conclusion

The project demonstrates how a greedy optimization
algorithm can improve elevator allocation.

The simulation successfully completed all generated
passenger requests and reduced the total passenger
travel time by 6.60% compared with the nearest
elevator algorithm in the tested scenario.
## ESP32 Hardware Integration Test

The system was successfully tested using a physical ESP32-S3 microcontroller running MicroPython v1.29.0.

The ESP32 executes the elevator allocation algorithm and communicates with the Python simulator over Wi-Fi using TCP and JSON on port 8080.

### Hardware Test Results

| Parameter | Result |
|---|---|
| Microcontroller | ESP32-S3 |
| Communication | Wi-Fi / TCP / JSON |
| Total requests | 100 |
| Completed requests | 100 |
| Completion rate | 100% |
| Average journey time | 8.78 seconds |
| Simulation time | 1746 seconds |
| Remaining waiting requests | 0 |
| Automatic startup after power cycle | Passed |
| Hardware integration test | Passed |

### Conclusion

The physical ESP32-S3 successfully performed elevator allocation and communicated with the graphical simulator. All 100 passenger requests were completed successfully. Automatic startup was also tested after disconnecting and reconnecting the microcontroller.
### Hardware Test Screenshot

![Successful ESP32 Hardware Test](hardware-test-result.png)

