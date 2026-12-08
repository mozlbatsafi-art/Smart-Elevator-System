import tkinter as tk
from tkinter import ttk


class GUI:

    def __init__(self, simulator):

        self.simulator = simulator
        self.running = False

        self.root = tk.Tk()
        self.root.title("Smart Elevator System")
        self.root.geometry("900x800")
        self.root.configure(bg="#f0f4f8")

        title = tk.Label(
            self.root,
            text="Smart Elevator System",
            font=("Arial", 24, "bold"),
            bg="#f0f4f8", fg="#0f172a"
        )
        title.pack(pady=15)

        self.canvas = tk.Canvas(
            self.root,
            width=800,
            height=400,
            bg="white"
        )
        self.canvas.pack()

        self.stats = tk.Label(
            self.root,
            font=("Arial", 13),
            bg="#f0f4f8", fg="#0f172a"
        )
        self.stats.pack(pady=10)

        controls = tk.Frame(self.root, bg="#f0f4f8")
        controls.pack(pady=10)

        tk.Button(
            controls, text="Start",
            width=12,
            command=self.start_simulation
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            controls, text="Pause",
            width=12,
            command=self.pause
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            controls, text="Step",
            width=12,
            command=self.step
        ).pack(side=tk.LEFT, padx=5)

        columns = ("ID", "Source", "Target",
                   "Elevator", "Status")

        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("Treeview",
                        background="white",
                        foreground="#0f172a",
                        fieldbackground="white",
                        rowheight=25)
        style.configure("Treeview.Heading",
                        background="#1e293b",
                        foreground="white")

        self.table = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            height=7
        )

        for column in columns:
            self.table.heading(column, text=column)
            self.table.column(
                column, width=140, anchor="center"
            )

        self.table.pack(pady=10)

        self.refresh()
        self.root.after(50, self.tick)

    def display_building(self):

    self.canvas.delete("all")

    building = self.simulator.building
    elevators = building.get_elevators()

    floor_height = 340 / building.num_floors
    shaft_width = 700 / len(elevators)

    # background
    self.canvas.create_rectangle(
        40, 20, 790, 370,
        fill="#f8fafc", outline="#1f2937", width=2
    )

    # floors and floor numbers
    for floor in range(building.min_floor, building.max_floor + 1):
        y = 360 - (floor - building.min_floor) * floor_height

        self.canvas.create_line(
            80, y, 770, y,
            fill="#d1d5db", width=1
        )

        self.canvas.create_text(
            60, y - floor_height / 2,
            text=str(floor),
            fill="#111827",
            font=("Arial", 12, "bold")
        )

    colors = ["#2563eb", "#16a34a", "#d97706"]

    for i, elevator in enumerate(elevators):

        shaft_left = 95 + i * shaft_width
        shaft_right = shaft_left + shaft_width - 30

        # shaft
        self.canvas.create_rectangle(
            shaft_left, 40,
            shaft_right, 360,
            outline="#9ca3af", width=2
        )

        # elevator position
        y = 360 - (
            elevator.current_floor - building.min_floor
        ) * floor_height

        cabin_top = y - floor_height + 6
        cabin_bottom = y - 6
        cabin_left = shaft_left + 8
        cabin_right = shaft_right - 8

        color = colors[i % len(colors)]

        # cabin shadow
        self.canvas.create_rectangle(
            cabin_left + 2, cabin_top + 2,
            cabin_right + 2, cabin_bottom + 2,
            fill="#cbd5e1", outline=""
        )

        # cabin outer body
        self.canvas.create_rectangle(
            cabin_left, cabin_top,
            cabin_right, cabin_bottom,
            fill=color, outline="#1f2937", width=2
        )

        # top indicator panel
        self.canvas.create_rectangle(
            cabin_left + 6, cabin_top + 6,
            cabin_right - 6, cabin_top + 24,
            fill="#0f172a", outline=""
        )

        direction = {1: "↑", -1: "↓", 0: "•"}
        status_symbol = direction[elevator.direction]

        if elevator.door_timer > 0:
            status_symbol = "OPEN"

        self.canvas.create_text(
            (cabin_left + cabin_right) / 2,
            cabin_top + 15,
            text=f"{status_symbol}  {len(elevator.passengers)}/{elevator.capacity}",
            fill="white",
            font=("Arial", 10, "bold")
        )

        # doors
        mid = (cabin_left + cabin_right) / 2
        door_gap = 8 if elevator.door_timer > 0 else 1

        self.canvas.create_rectangle(
            cabin_left + 6, cabin_top + 28,
            mid - door_gap, cabin_bottom - 6,
            fill="#e5e7eb", outline="#6b7280"
        )

        self.canvas.create_rectangle(
            mid + door_gap, cabin_top + 28,
            cabin_right - 6, cabin_bottom - 6,
            fill="#e5e7eb", outline="#6b7280"
        )

        # door handles
        self.canvas.create_line(
            mid - door_gap - 4, cabin_top + 45,
            mid - door_gap - 4, cabin_top + 65,
            fill="#6b7280", width=2
        )

        self.canvas.create_line(
            mid + door_gap + 4, cabin_top + 45,
            mid + door_gap + 4, cabin_top + 65,
            fill="#6b7280", width=2
        )

        # elevator label
        self.canvas.create_text(
            (shaft_left + shaft_right) / 2,
            385,
            text=f"Elevator {elevator.elevator_id}",
            font=("Arial", 12, "bold"),
            fill="#111827"
        )

        self.canvas.delete("all")

        building = self.simulator.building
        elevators = building.get_elevators()

        floor_height = 340 / building.num_floors
        shaft_width = 700 / len(elevators)

        for floor in range(
            building.min_floor,
            building.max_floor + 1
        ):

            y = 360 - (
                floor - building.min_floor
            ) * floor_height

            self.canvas.create_line(
                50, y, 780, y, fill="#cccccc"
            )

            self.canvas.create_text(
                25, y - floor_height / 2,
                text=str(floor), fill="#0f172a"
            )

        colors = ["#2563eb", "#16a34a", "#d97706"]

        for i, elevator in enumerate(elevators):

            x = 65 + i * shaft_width

            y = 360 - (
                elevator.current_floor -
                building.min_floor
            ) * floor_height

            color = colors[i % len(colors)]

            self.canvas.create_rectangle(
                x, 20,
                x + shaft_width - 20, 360,
                outline="#aaaaaa"
            )

            self.canvas.create_rectangle(
                x + 5, y - floor_height + 3,
                x + shaft_width - 25, y - 3,
                fill=color
            )

            direction = {1: "UP", -1: "DOWN",
                         0: "IDLE"}

            status = direction[elevator.direction]

            if elevator.door_timer > 0:
                status = "OPEN"

            self.canvas.create_text(
                x + (shaft_width - 20) / 2,
                y - floor_height / 2,
                text=f"{status} | "
                     f"{len(elevator.passengers)}"
                     f"/{elevator.capacity}",
                fill="white"
            )

            self.canvas.create_text(
                x + (shaft_width - 20) / 2,
                380,
                text=f"Elevator {elevator.elevator_id}",
                font=("Arial", 12, "bold"), fill="#0f172a"
            )

    def display_statistics(self):

        stats = self.simulator.calculate_statistics()

        self.stats.config(
            text=(
                f"Time: {self.simulator.current_time}s"
                f"   |   Completed: "
                f"{stats['completed_requests']}"
                f"/{stats['total_requests']}"
                f"   |   Avg travel: "
                f"{stats['average_travel_time']:.2f}s"
            )
        )

    def display_requests(self):

        for item in self.table.get_children():
            self.table.delete(item)

        requests = self.simulator.requests[
            :self.simulator.next_request
        ]

        for request in reversed(requests[-7:]):

            if request.arrival_time is not None:
                status = "Completed"

            elif request.pickup_time is not None:
                status = "In elevator"

            elif request.elevator_id is not None:
                status = "Waiting"

            else:
                status = "Pending"

            self.table.insert(
                "", "end",
                values=(
                    request.request_id,
                    request.source,
                    request.target,
                    request.elevator_id or "-",
                    status
                )
            )

    def refresh(self):
        self.display_building()
        self.display_statistics()
        self.display_requests()

    def start_simulation(self):
        if not self.simulator.is_finished():
            self.running = True

    def pause(self):
        self.running = False

    def step(self):

        if self.simulator.is_finished():
            self.running = False
            return

        if self.simulator.current_time >= (
            self.simulator.duration + 86400
        ):
            self.running = False
            self.stats.config(text="Simulation limit reached")
            return

        self.simulator.step()
        self.refresh()

        if self.simulator.is_finished():
            self.running = False
            self.stats.config(
                text=self.stats.cget("text")
                + " | Finished"
            )

    def tick(self):

        if self.running:
            self.step()

        self.root.after(50, self.tick)

    def run(self):
        self.root.mainloop()
