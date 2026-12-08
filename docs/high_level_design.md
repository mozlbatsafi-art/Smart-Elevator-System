# High-Level Design

## System Overview
The smart elevator system consists of a Python
simulator and an ESP32 microcontroller connected
through WiFi.

## Main Components

### 1. Building
Manages the building floors and elevators.

### 2. Elevator
Maintains the current floor, direction, capacity,
passengers and scheduled stops.

### 3. Request Generator
Generates passenger requests based on the JSON
simulation parameters.

### 4. Allocation Algorithm
Evaluates the available elevators and selects
the elevator with the lowest estimated cost.

### 5. Simulator
Manages simulation time, elevator movement,
passenger requests and arrival times.

### 6. Graphical User Interface (GUI)
Displays elevator movement, passenger requests,
allocated elevators and simulation results.

### 7. ESP32 Controller
Receives passenger requests and elevator states
through WiFi, executes the allocation algorithm
and returns the selected elevator ID.

### 8. Statistics and Output
Calculates total and average passenger travel
times and records elevator stops.

## Communication
The Python simulator sends passenger requests
and current elevator states to the ESP32.

The ESP32 returns the selected elevator ID.
The simulator updates the elevator schedule.

## Simulation Modes
- Local Python allocation.
- Remote ESP32 allocation through WiFi.

## Configuration
All simulation parameters are stored in JSON files.
