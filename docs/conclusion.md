# Conclusion and Results

## Project Summary

We developed a smart elevator allocation system
using Python and Object-Oriented Programming.

The system receives passenger requests and selects
an elevator using a Greedy Cost-Based Algorithm.

The project includes a simulator, graphical
interface, automatic request generator, JSON
configuration, automated tests and ESP32 code.

## Simulation Results

- Number of floors: 10
- Number of elevators: 3
- Total requests: 100
- Completed requests: 100
- Average waiting time: 1.96 seconds
- Average travel time: 8.78 seconds
- Total travel time: 878 seconds
- Total elevator stops: 200

## Algorithm Comparison

Greedy Algorithm: 878 seconds.
Nearest Elevator Algorithm: 940 seconds.

The Greedy Algorithm reduced the total passenger
travel time by 62 seconds, representing an
improvement of 6.60% in the tested scenario.

## Testing

All six automated tests passed successfully.
The graphical interface was tested on macOS.

## Limitations

- The greedy algorithm does not guarantee
  a globally optimal solution.
- Physical ESP32 testing is still pending.
- Physical sensors are not implemented.
- Additional traffic scenarios should be tested.

## Future Improvements

- Physical ESP32 integration testing.
- Real-time sensor integration.
- Rush-hour traffic simulation.
- Improved passenger grouping.
- Testing with larger buildings.

## Final Conclusion

The software simulation achieved its main goal
in the tested scenario by reducing total passenger
travel time compared with the baseline algorithm.

The results demonstrate the potential benefits
of smart elevator allocation.
