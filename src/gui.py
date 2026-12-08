"""Smart Elevator System — building and cabin visualization."""
import tkinter as tk
from tkinter import ttk
from collections import Counter

BG = "#101722"
PANEL = "#1a2534"
TEXT = "#edf3fa"
MUTED = "#a7b7cb"
ACCENTS = ["#58a6ff", "#45d6a0", "#ffbf69", "#c4a5ff"]


class GUI:
    def __init__(self, simulator):
        self.simulator = simulator
        self.running = False
        self.root = tk.Tk()
        self.root.title("Smart Elevator System | Control Center")
        self.root.geometry("1000x790")
        self.root.minsize(780, 670)
        self.root.configure(bg=BG)

        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=22, pady=(14, 7))
        tk.Label(header, text="SMART ELEVATOR SYSTEM", bg=BG, fg=TEXT,
                 font=("Arial", 23, "bold")).pack(anchor="w")
        tk.Label(header, text="BUILDING CONTROL CENTER  /  LIVE SIMULATION",
                 bg=BG, fg=MUTED, font=("Arial", 10)).pack(anchor="w")

        metrics = tk.Frame(self.root, bg=BG)
        metrics.pack(fill="x", padx=22, pady=(0, 8))
        self.metric_values = {}
        for key, name in [("time", "SIMULATION TIME"), ("completed", "COMPLETED"),
                          ("average", "AVG. JOURNEY"), ("waiting", "WAITING NOW")]:
            card = tk.Frame(metrics, bg=PANEL, padx=12, pady=6)
            card.pack(side="left", fill="both", expand=True, padx=(0, 5))
            tk.Label(card, text=name, bg=PANEL, fg=MUTED,
                     font=("Arial", 9, "bold")).pack(anchor="w")
            value = tk.Label(card, text="--", bg=PANEL, fg=TEXT,
                             font=("Arial", 17, "bold"))
            value.pack(anchor="w")
            self.metric_values[key] = value

        self.canvas = tk.Canvas(self.root, width=940, height=440,
                                bg="#202c3b", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=22)
        self.canvas.bind("<Configure>", lambda event: self.display_building())

        controls = tk.Frame(self.root, bg=BG)
        controls.pack(fill="x", padx=22, pady=7)
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("Control.TButton", padding=(12, 5), font=("Arial", 10, "bold"),
                        background="#26374b", foreground=TEXT)
        style.map("Control.TButton", background=[("active", "#36516c")])
        for label, command in [("Start", self.start_simulation),
                               ("Pause", self.pause), ("Step", self.step)]:
            ttk.Button(controls, text=label, command=command,
                       style="Control.TButton").pack(side="left", padx=(0, 5))
        self.speed = tk.StringVar(value="20x")
        tk.Label(controls, text="Speed", bg=BG, fg=MUTED).pack(side="left", padx=(12, 4))
        ttk.Combobox(controls, textvariable=self.speed, values=("1x", "5x", "20x", "50x"),
                     width=5, state="readonly").pack(side="left")
        self.stats = tk.Label(controls, text="READY", bg=BG, fg=ACCENTS[1],
                              font=("Arial", 11, "bold"))
        self.stats.pack(side="right")

        style.configure("Treeview", background=PANEL, fieldbackground=PANEL,
                        foreground=TEXT, rowheight=23, borderwidth=0,
                        font=("Arial", 11))
        style.configure("Treeview.Heading", background="#324359", foreground=TEXT,
                        font=("Arial", 10, "bold"), padding=4)
        style.map("Treeview", background=[("selected", "#345574")],
                  foreground=[("selected", "white")])
        table_frame = tk.Frame(self.root, bg=BG)
        table_frame.pack(fill="x", padx=22, pady=(0, 12))
        columns = ("ID", "Source", "Target", "Elevator", "Status")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=4)
        for column in columns:
            self.table.heading(column, text=column)
            self.table.column(column, width=110, minwidth=50, anchor="center")
        self.table.column("Status", width=200)
        self.table.pack(fill="x")
        self.table.tag_configure("Completed", foreground="#75e3b1")
        self.table.tag_configure("Waiting", foreground="#ffbf69")
        self.table.tag_configure("Pending", foreground="#ffbf69")
        self.table.tag_configure("In elevator", foreground="#8ec4ff")
        self.refresh()
        self.root.after(50, self.tick)

    def waiting_counts(self):
        return Counter(r.source for r in self.simulator.requests[:self.simulator.next_request]
                       if r.pickup_time is None and r.arrival_time is None)

    def person(self, x, y, scale, color):
        c = self.canvas
        c.create_oval(x-3*scale, y-15*scale, x+3*scale, y-9*scale,
                      fill=color, outline="")
        c.create_line(x, y-8*scale, x, y-3*scale, fill=color, width=max(1, 3*scale))
        c.create_line(x-4*scale, y-6*scale, x+4*scale, y-6*scale,
                      fill=color, width=max(1, 2*scale))
        c.create_line(x-3*scale, y+2*scale, x, y-3*scale, x+3*scale, y+2*scale,
                      fill=color, width=max(1, 2*scale))

    def metal_panel(self, x1, y1, x2, y2):
        c = self.canvas
        if x2 <= x1 or y2 <= y1:
            return
        # Brushed steel: narrow bands in a muted metallic gradient.
        shades = ("#8795a2", "#aab6c0", "#dbe3e9", "#f0f4f6",
                  "#c9d4dc", "#a3b0bc", "#7f8e9b")
        for i, shade in enumerate(shades):
            a = x1 + (x2-x1)*i/len(shades)
            b = x1 + (x2-x1)*(i+1)/len(shades)
            c.create_rectangle(a, y1, b, y2, fill=shade, outline="")
        c.create_rectangle(x1, y1, x2, y2, outline="#647382")

    def display_building(self):
        c = self.canvas
        c.delete("all")
        b = self.simulator.building
        elevators = b.get_elevators()
        if not elevators:
            return
        w, h = c.winfo_width(), c.winfo_height()
        if w < 100 or h < 100:
            w, h = 940, 440
        left, right = 14, w-14
        roof, base = 45, h-15
        floor_h = (base-roof)/b.num_floors
        lobby_right = min(150, w*0.19)
        shaft_w = (right-lobby_right-10)/len(elevators)
        waits = self.waiting_counts()
        c.create_rectangle(left, roof, right, base, fill="#dce2e7", outline="#8998a7", width=2)
        c.create_text(29, 22, text="FLOOR / LOBBY", anchor="w", fill=TEXT,
                      font=("Arial", 10, "bold"))

        for f in range(b.min_floor, b.max_floor+1):
            y = base-(f-b.min_floor)*floor_h
            c.create_rectangle(left+2, y-floor_h+1, lobby_right, y-1,
                               fill="#e8edf0" if f%2 else "#cfd9e0", outline="")
            c.create_line(left, y, right, y, fill="#92a0ab", width=2)
            c.create_text(33, y-floor_h/2, text=f"{f:02d}", fill="#253547",
                          font=("Arial", max(8, min(12, int(floor_h*.35))), "bold"))
            count = waits[f]
            if count:
                scale = min(1, floor_h/24)
                for j in range(min(count, 3)):
                    self.person(55+j*15, y-floor_h*.30, scale, "#a35613")
                if count > 3:
                    c.create_text(113, y-floor_h/2, text=f"+{count-3}",
                                  fill="#9c4d10", font=("Arial", 9, "bold"))

        for i, e in enumerate(elevators):
            accent = ACCENTS[i%len(ACCENTS)]
            x1 = lobby_right+10+i*shaft_w
            x2 = x1+shaft_w-12
            mid = (x1+x2)/2
            c.create_rectangle(x1, roof, x2, base, fill="#334352", outline="#687989", width=2)
            for x in (x1+7, x2-7):
                c.create_line(x, roof+1, x, base, fill="#94a5b5", width=2)
                c.create_line(x+2, roof+1, x+2, base, fill="#172330", width=1)
            for f in range(b.min_floor, b.max_floor+1):
                fy = base-(f-b.min_floor)*floor_h
                c.create_line(x1+2, fy, x2-2, fy, fill="#546779")

            opened = e.door_timer > 0
            direction = {1: "UP", -1: "DOWN", 0: "IDLE"}.get(e.direction, "IDLE")
            status = "OPEN" if opened else direction
            load = len(e.passengers)
            c.create_rectangle(x1, 5, x2, 37, fill="#111b28", outline=accent)
            c.create_text(mid, 13, text=f"ELEVATOR {e.elevator_id}", fill=accent,
                          font=("Arial", 10, "bold"))
            c.create_text(mid, 28, text=f"F {e.current_floor:g}  |  {status}  |  {load}/{e.capacity}",
                          fill=TEXT, font=("Arial", 10))

            # Cabin is drawn entirely inside one floor cell. Coordinates scale
            # with the floor height, so doors never extend outside the cabin.
            y = base-(e.current_floor-b.min_floor)*floor_h
            cy1, cy2 = y-floor_h+2, y-2
            cab_h = cy2-cy1
            half = min((x2-x1)*.40, max(21, cab_h*1.1))
            cx1, cx2 = mid-half, mid+half
            c.create_line(mid, roof, mid, max(roof, cy1), fill="#b7c4cd", width=2)
            c.create_rectangle(cx1+3, cy1+2, cx2+3, cy2+2, fill="#17222f", outline="")
            c.create_rectangle(cx1, cy1, cx2, cy2, fill="#8796a4", outline=accent, width=2)
            panel_bottom = cy1+cab_h*.28
            c.create_rectangle(cx1+3, cy1+2, cx2-3, panel_bottom,
                               fill="#16202b", outline="")
            if cab_h >= 22:
                c.create_text(mid, (cy1+panel_bottom)/2+1,
                              text=f"{e.current_floor:g}  {status}", fill=accent,
                              font=("Arial", max(7, min(10, int(cab_h*.21))), "bold"))
            dx1, dx2 = cx1+4, cx2-4
            dy1, dy2 = panel_bottom+1, cy2-3
            c.create_rectangle(dx1, dy1, dx2, dy2, fill="#263440", outline="#53616e")
            if opened:
                # Visualize doors open while the simulator's door timer is active.
                c.create_rectangle(dx1+1, dy1+1, dx2-1, dy2-1, fill="#eadab8", outline="")
                c.create_rectangle(dx1+1, dy2-3, dx2-1, dy2-1, fill="#a99b83", outline="")
                for j in range(min(load, 3)):
                    scale = min(.8, max(.25, (dy2-dy1)/20))
                    self.person(mid+(j-(min(load,3)-1)/2)*9, dy2-3, scale, "#35465b")
                gap = (dx2-dx1)*.28
            else:
                gap = .6
            self.metal_panel(dx1, dy1, mid-gap, dy2)
            self.metal_panel(mid+gap, dy1, dx2, dy2)
            c.create_line(cx1+3, cy2-2, cx2-3, cy2-2, fill="#e8eff4", width=1)

    def display_statistics(self):
        stats = self.simulator.calculate_statistics()
        values = {"time": f"{self.simulator.current_time:g} s",
                  "completed": f"{stats['completed_requests']} / {stats['total_requests']}",
                  "average": f"{stats['average_travel_time']:.2f} s",
                  "waiting": str(sum(self.waiting_counts().values()))}
        for key, value in values.items():
            self.metric_values[key].config(text=value)

    def display_requests(self):
        self.table.delete(*self.table.get_children())
        requests = self.simulator.requests[:self.simulator.next_request]
        for r in reversed(requests[-4:]):
            status = ("Completed" if r.arrival_time is not None else
                      "In elevator" if r.pickup_time is not None else
                      "Waiting" if r.elevator_id is not None else "Pending")
            self.table.insert("", "end", values=(r.request_id, r.source, r.target,
                              r.elevator_id or "-", status), tags=(status,))

    def refresh(self):
        self.display_building()
        self.display_statistics()
        self.display_requests()

    def start_simulation(self):
        if not self.simulator.is_finished():
            self.running = True
            self.stats.config(text="RUNNING")

    def pause(self):
        self.running = False
        if not self.simulator.is_finished():
            self.stats.config(text="PAUSED")

    def step(self):
        if self.simulator.is_finished():
            self.running = False
            self.stats.config(text="FINISHED")
            return
        if self.simulator.current_time >= self.simulator.duration+86400:
            self.running = False
            self.stats.config(text="TIME LIMIT REACHED")
            return
        self.simulator.step()
        self.refresh()
        if self.simulator.is_finished():
            self.running = False
            self.stats.config(text="FINISHED")

    def tick(self):
        if self.running:
            self.step()
        delay = max(1, int(1000*self.simulator.time_step/int(self.speed.get()[:-1])))
        self.root.after(delay if self.running else 50, self.tick)

    def run(self):
        self.root.mainloop()
