# Testing Strategy

## Testing Method

The system was tested using Python unittest,
integration testing and manual GUI testing.

## Unit Tests

1. Request time calculations - PASSED
2. Request generator validation - PASSED
3. Building initialization - PASSED
4. Elevator capacity validation - PASSED
5. Elevator allocation - PASSED
6. Complete simulation - PASSED

## Test Results

Total tests: 6
Passed: 6
Failed: 0
Success rate: 100%

## Integration Testing

The simulation was tested with:
- 10 floors
- 3 elevators
- 100 passenger requests
- 8 passengers per elevator

All 100 passenger requests were completed.

## GUI Testing

The graphical interface was tested on macOS.
Elevator movement and passenger allocation
were displayed successfully.

## Algorithm Benchmark

Greedy Cost-Based Algorithm:
- Total travel time: 878 seconds
- Average travel time: 8.78 seconds

Nearest Elevator Algorithm:
- Total travel time: 940 seconds
- Average travel time: 9.40 seconds

Improvement: 6.60%

Both algorithms used the same configuration
and passenger requests.

## ESP32 Testing

The ESP32 firmware and WiFi client were
prepared but have not yet been tested
on physical hardware.

Future tests:
- WiFi connection
- JSON communication
- Allocation result validation
- Response time
- Connection failure handling
