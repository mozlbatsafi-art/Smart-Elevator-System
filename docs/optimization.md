# Optimization Problem

## Problem Description
The system manages multiple elevators in a multi-story building.
Each passenger requests an elevator by selecting a source floor
and a destination floor.

## Input
- Number of floors
- Number of elevators
- Elevator positions
- Elevator directions
- Elevator capacity
- Scheduled stops
- Passenger request time
- Source floor
- Destination floor

## Output
The ID of the elevator assigned to each passenger request.

## Objective
Minimize the total time between passenger requests and arrival
at their destination floors.

## Constraints
- Each request must be assigned to one elevator.
- Elevators cannot exceed their maximum capacity.
- Elevators must operate within the building floor limits.
- Passengers must be picked up before reaching their destination.
- Requests must be processed in real time.

## Proposed Solution
For each new request, calculate the estimated travel time
and additional delay for each elevator.
Select the elevator with the lowest estimated total cost.
