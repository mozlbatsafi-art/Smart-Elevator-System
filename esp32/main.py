import network
import socket
import json
import time
import math


WIFI_NAME = "YOUR_WIFI_NAME"
WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"
PORT = 8080


def connect_wifi():

    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)

    if not wlan.isconnected():
        wlan.connect(WIFI_NAME, WIFI_PASSWORD)

        for i in range(30):
            if wlan.isconnected():
                break
            time.sleep(1)

    if not wlan.isconnected():
        raise RuntimeError("WiFi connection failed")

    print("ESP32 IP:", wlan.ifconfig()[0])


def rounded_time(duration, step):

    return math.ceil(duration / step) * step


def simulate_schedule(elevator, schedule, now, step):

    floor = elevator["floor"]
    onboard = set(elevator["passengers"])

    now += rounded_time(
        elevator["door_timer"], step
    )

    arrivals = {}
    index = 0

    while index < len(schedule):

        next_floor = schedule[index][0]

        travel = rounded_time(
            abs(next_floor - floor) / elevator["speed"],
            step
        )

        now += travel
        floor = next_floor

        while index < len(schedule):

            stop_floor, action, rid = schedule[index]

            if stop_floor != floor:
                break

            if action == "pickup":

                if len(onboard) >= elevator["capacity"]:
                    return None

                if rid in onboard or rid in arrivals:
                    return None

                onboard.add(rid)

            elif action == "dropoff":

                if rid not in onboard:
                    return None

                onboard.remove(rid)
                arrivals[rid] = now

            index += 1

        if travel == 0:
            now += step

        now += rounded_time(
            elevator["door_time"], step
        )

    if onboard:
        return None

    return arrivals


def allocate(payload):

    request = payload["request"]
    now = payload["current_time"]
    step = payload["time_step"]

    rid = request["id"]

    best_cost = float("inf")

    result = {
        "elevator_id": None,
        "pickup_index": None,
        "dropoff_index": None
    }

    elevators = sorted(
        payload["elevators"],
        key=lambda e: e["id"]
    )

    for elevator in elevators:

        original = elevator["stops"]

        baseline = simulate_schedule(
            elevator, original, now, step
        )

        if baseline is None:
            continue

        n = len(original)

        for i in range(n + 1):

            for j in range(i + 1, n + 2):

                schedule = list(original)

                schedule.insert(
                    i, [request["src"], "pickup", rid]
                )

                schedule.insert(
                    j, [request["target"], "dropoff", rid]
                )

                arrivals = simulate_schedule(
                    elevator, schedule, now, step
                )

                if arrivals is None:
                    continue

                cost = arrivals[rid] - request["time"]

                for old_id in baseline:

                    cost += (
                        arrivals[old_id] -
                        baseline[old_id]
                    )

                if cost < best_cost:

                    best_cost = cost

                    result = {
                        "elevator_id": elevator["id"],
                        "pickup_index": i,
                        "dropoff_index": j
                    }

    return result


def start_server():

    connect_wifi()

    server = socket.socket()
    server.bind(("0.0.0.0", PORT))
    server.listen(1)

    print("ESP32 server is running")

    while True:

        client, address = server.accept()

        try:
            client.settimeout(10)

            data = client.readline()

            payload = json.loads(data.decode())
            result = allocate(payload)

            response = json.dumps(result) + "\n"
            client.write(response.encode())

        except Exception as error:

            response = json.dumps({
                "error": str(error)
            }) + "\n"

            client.write(response.encode())

        finally:
            client.close()


if __name__ == "__main__":
    start_server()
