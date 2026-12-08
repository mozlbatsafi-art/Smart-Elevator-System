# Allocation Algorithm

## Algorithm Name
Greedy Cost-Based Allocation

## Goal
Minimize the total passenger travel time
from the request time to the destination.

## Cost Function

Cost = Pickup Time + Ride Time + Additional Delay

Pickup Time:
Estimated time until the passenger enters the elevator.

Ride Time:
Estimated time from pickup to destination.

Additional Delay:
Total additional delay for previously assigned passengers.

## Algorithm Steps

1. Receive a new passenger request.
2. Read the current state of all elevators.
3. Evaluate each elevator.
4. Test possible pickup and destination positions
   in its existing schedule.
5. Reject schedules that violate capacity or
   pickup-before-destination constraints.
6. Calculate the estimated cost of each valid schedule.
7. Select the elevator and schedule with the lowest cost.
8. Assign the request and update the scheduled stops.
9. If no valid schedule exists, keep the request
   pending and retry later.

## Pseudocode

best_cost = infinity
best_elevator = None
best_schedule = None

for each elevator:
    for each valid candidate schedule:
        cost = calculate_cost(candidate schedule)

        if cost < best_cost:
            best_cost = cost
            best_elevator = elevator
            best_schedule = candidate schedule

return best_elevator, best_schedule

## Tie Breaking

If two elevators have the same cost,
select the elevator with the lower ID.

## Advantages

- Supports real-time allocation.
- Considers elevator direction and scheduled stops.
- Reduces unnecessary stops.
- Considers elevator capacity.
- Can be implemented in Python and on ESP32.

## Limitations

The algorithm uses a greedy approach and
does not guarantee a globally optimal solution.
Future passenger requests are unknown.
