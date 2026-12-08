# Low-Level Design

## 1. Request Class

Attributes:
- request_id
- time
- source
- target
- elevator_id
- pickup_time
- arrival_time

Public Methods:
- assign(elevator_id)
- pickup(time)
- complete(time)
- get_total_time()

## 2. Elevator Class

Attributes:
- elevator_id
- current_floor
- direction
- capacity
- passengers
- stops
- speed
- door_time

Public Methods:
- move()
- add_request(request)
- get_status()
- is_full()
- process_stop(time)

## 3. Building Class

Attributes:
- num_floors
- elevators

Public Methods:
- add_elevator(elevator)
- get_elevators()
- assign_request(request, elevator_id)
- update(time)

## 4. Allocator Class

Public Methods:
- calculate_cost(elevator, request, time)
- select_elevator(elevators, request, time)

## 5. RequestGenerator Class

Attributes:
- config
- seed

Public Methods:
- generate_requests()
- save_requests(filename)

## 6. Simulator Class

Attributes:
- building
- allocator
- requests
- current_time
- completed_requests

Public Methods:
- run()
- step()
- process_requests()
- calculate_statistics()
- export_results(filename)

## 7. GUI Class

Attributes:
- simulator

Public Methods:
- display_building()
- update_elevators()
- display_statistics()
- start_simulation()

## 8. ESP32Client Class

Attributes:
- ip_address
- port

Public Methods:
- connect()
- send_request(request, elevators)
- receive_allocation()
- disconnect()

## Design Principles

- Encapsulation
- Abstraction
- Modularity
- Separation of responsibilities
- Reusability

Each class has a specific responsibility.
The simulator coordinates the components.
The allocation algorithm can run locally
in Python or remotely on the ESP32.
