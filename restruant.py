import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# -----------------------------
# Scheduling Logic (The Brain)
# -----------------------------
def sjf_algorithm(processes):
    time = 0
    schedule = []
    pending = sorted(processes, key=lambda x: x[1])
    ready_queue = []
    while pending or ready_queue:
        while pending and pending[0][1] <= time:
            ready_queue.append(pending.pop(0))
        if ready_queue:
            shortest = min(ready_queue, key=lambda x: x[2])
            ready_queue.remove(shortest)
            pid, at, bt, pr = shortest
            schedule.append((pid, time, time + bt))
            time += bt
        else:
            time = pending[0][1]
    return schedule

def priority_algorithm(processes):
    time = 0
    schedule = []
    pending = sorted(processes, key=lambda x: x[1])
    ready_queue = []
    while pending or ready_queue:
        while pending and pending[0][1] <= time:
            ready_queue.append(pending.pop(0))
        if ready_queue:
            highest = max(ready_queue, key=lambda x: x[3])
            ready_queue.remove(highest)
            pid, at, bt, pr = highest
            schedule.append((pid, time, time + bt))
            time += bt
        else:
            time = pending[0][1]
    return schedule

# -----------------------------
# GUI Application (The UI)
# -----------------------------
class RestaurantApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chef's Pink Kitchen")
        self.root.geometry("600x650")
        
        # Color Palette
        self.bg_main = "#FFE4E1"      # Misty Rose (Lightest)
        self.bg_frame = "#FFC0CB"     # Pink (Medium)
        self.btn_color = "#FF69B4"    # Hot Pink (Darkest)
        self.text_color = "#8B2252"   # Deep Berry (For text)

        self.root.configure(bg=self.bg_main)
        self.orders = []

        # Input Frame
        input_frame = tk.LabelFrame(root, text="New Order Details", bg=self.bg_frame, fg=self.text_color, font=("Arial", 10, "bold"), padx=10, pady=10)
        input_frame.pack(pady=20, padx=20, fill="x")

        # Labels & Entries
        tk.Label(input_frame, text="Order ID:", bg=self.bg_frame, fg=self.text_color).grid(row=0, column=0)
        self.ent_id = tk.Entry(input_frame, bg="white")
        self.ent_id.grid(row=0, column=1, pady=5)

        tk.Label(input_frame, text="Arrival (Min):", bg=self.bg_frame, fg=self.text_color).grid(row=0, column=2)
        self.ent_at = tk.Entry(input_frame, width=10)
        self.ent_at.grid(row=0, column=3)

        tk.Label(input_frame, text="Cook Time (Min):", bg=self.bg_frame, fg=self.text_color).grid(row=1, column=0)
        self.ent_bt = tk.Entry(input_frame)
        self.ent_bt.grid(row=1, column=1, pady=5)

        tk.Label(input_frame, text="Priority (1-10):", bg=self.bg_frame, fg=self.text_color).grid(row=1, column=2)
        self.ent_pr = tk.Entry(input_frame, width=10)
        self.ent_pr.grid(row=1, column=3)

        # Buttons
        tk.Button(input_frame, text="Add Order", command=self.add_order, bg=self.btn_color, fg="white", font=("Arial", 9, "bold")).grid(row=2, column=0, columnspan=4, sticky="ew", pady=10)

        # Output Display
        self.txt_display = tk.Text(root, height=12, bg="white", fg=self.text_color, font=("Consolas", 10))
        self.txt_display.pack(padx=20, pady=5, fill="both", expand=True)

        # Bottom Control Buttons
        btn_frame = tk.Frame(root, bg=self.bg_main)
        btn_frame.pack(fill="x", padx=20, pady=20)
        
        tk.Button(btn_frame, text="Run SJF Schedule", command=lambda: self.run("SJF"), bg=self.btn_color, fg="white", height=2).pack(side="left", expand=True, fill="x", padx=5)
        tk.Button(btn_frame, text="Run Priority Schedule", command=lambda: self.run("Priority"), bg="#DB7093", fg="white", height=2).pack(side="left", expand=True, fill="x", padx=5)

    def add_order(self):
        try:
            oid = self.ent_id.get()
            at = int(self.ent_at.get())
            bt = int(self.ent_bt.get())
            pr = int(self.ent_pr.get())
            self.orders.append((oid, at, bt, pr))
            self.txt_display.insert(tk.END, f"🌸 Added: {oid} (AT:{at}, BT:{bt}, PR:{pr})\n")
            self.ent_id.delete(0, tk.END); self.ent_at.delete(0, tk.END); self.ent_bt.delete(0, tk.END); self.ent_pr.delete(0, tk.END)
        except:
            messagebox.showerror("Error", "Please enter valid numbers!")

    def run(self, mode):
        if not self.orders: return
        schedule = sjf_algorithm(self.orders) if mode == "SJF" else priority_algorithm(self.orders)
        self.plot_gantt(schedule, mode)

    def plot_gantt(self, schedule, mode):
        # Shades of pink for the bars
        pink_shades = ["#FFB6C1", "#FF69B4", "#DB7093", "#C71585", "#FFC0CB"]
        fig, ax = plt.subplots(figsize=(8, 3))
        fig.patch.set_facecolor('#FFE4E1') # Misty Rose background for the chart
        
        for i, (pid, start, finish) in enumerate(schedule):
            color = pink_shades[i % len(pink_shades)]
            ax.barh(0, finish - start, left=start, color=color, edgecolor='white', height=0.5)
            ax.text(start + (finish - start)/2, 0, pid, ha='center', va='center', color='white', fontweight='bold')
        
        ax.set_facecolor('#FFF0F5') # Lavender Blush plot area
        ax.set_yticks([])
        ax.set_xlabel("Time (Minutes)")
        ax.set_title(f"Kitchen Flow: {mode} (Pink Mode)")
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantApp(root)
    root.mainloop()