import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image, ImageTk

# Function to calculate Lines of Code (LOC)
def calculate_loc():
    try:
        file_path = file_path_field.get()
        with open(file_path, 'r') as file:
            lines_of_code = sum(1 for line in file if line.strip())  # Count non-empty lines
        result_area_loc.config(state=tk.NORMAL)
        result_area_loc.delete(1.0, tk.END)
        result_area_loc.insert(tk.END, f"Lines of Code (LOC): {lines_of_code}")
        result_area_loc.config(state=tk.DISABLED)
    except FileNotFoundError:
        messagebox.showerror("File Not Found", "The specified file does not exist.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

# Agile Metrics Calculation
def calculate_agile_metrics():
    try:
        cycle_time = int(cycle_time_field.get())
        lead_time = int(lead_time_field.get())
        throughput = int(throughput_field.get())
        wip = int(wip_field.get())
        blocked_time = int(blocked_time_field.get())

        # Flow efficiency = throughput / (wip + blocked_time)
        flow_efficiency = throughput / (wip + blocked_time) * 100 if (wip + blocked_time) != 0 else 0
        velocity = throughput * cycle_time  # Example velocity formula

        result_area_agile.config(state=tk.NORMAL)
        result_area_agile.delete(1.0, tk.END)
        result_area_agile.insert(tk.END, f"Cycle Time: {cycle_time} days\nLead Time: {lead_time} days\nThroughput: {throughput}\n")
        result_area_agile.insert(tk.END, f"WIP: {wip}\nBlocked Time: {blocked_time} days\nFlow Efficiency: {flow_efficiency}%\nVelocity: {velocity}")
        result_area_agile.config(state=tk.DISABLED)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values.")

# Cyclomatic Complexity Calculation
def calculate_cyclomatic_complexity():
    try:
        num_decisions = int(decisions_field.get())
        num_edges = int(edges_field.get())
        num_nodes = int(nodes_field.get())

        cyclomatic_complexity = num_edges - num_nodes + 2 * num_decisions
        result_area_cyclomatic.config(state=tk.NORMAL)
        result_area_cyclomatic.delete(1.0, tk.END)
        result_area_cyclomatic.insert(tk.END, f"Cyclomatic Complexity: {cyclomatic_complexity}")
        result_area_cyclomatic.config(state=tk.DISABLED)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for Cyclomatic Complexity.")

# Cognitive Complexity Calculation
def calculate_cognitive_complexity():
    try:
        num_loops = int(loops_field.get())
        num_conditionals = int(conditionals_field.get())
        cognitive_complexity = num_loops + num_conditionals  # Simplified formula
        result_area_cognitive.config(state=tk.NORMAL)
        result_area_cognitive.delete(1.0, tk.END)
        result_area_cognitive.insert(tk.END, f"Cognitive Complexity: {cognitive_complexity}")
        result_area_cognitive.config(state=tk.DISABLED)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for Cognitive Complexity.")

# COCOMO I Calculation
def calculate_cocomo1():
    try:
        loc = int(loc_cocomo_field.get())
        a, b = 2.4, 1.05  # Constants for organic project type
        effort = a * (loc ** b)
        result_area_cocomo.config(state=tk.NORMAL)
        result_area_cocomo.delete(1.0, tk.END)
        result_area_cocomo.insert(tk.END, f"Effort (COCOMO I) = {effort:.2f} person-months")
        result_area_cocomo.config(state=tk.DISABLED)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid LOC value for COCOMO I.")

# COCOMO II Calculation
def calculate_cocomo2():
    try:
        loc = int(loc_cocomo_field.get())
        scale_factor = float(scale_factor_field.get())
        a, b = 2.5, 1.1  # Constants for COCOMO II
        effort = a * (loc ** b) * scale_factor
        result_area_cocomo.config(state=tk.NORMAL)
        result_area_cocomo.delete(1.0, tk.END)
        result_area_cocomo.insert(tk.END, f"Effort (COCOMO II) = {effort:.2f} person-months")
        result_area_cocomo.config(state=tk.DISABLED)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid values for LOC and scale factor.")

# Function Point Analysis (FPA)
def calculate_fpa():
    try:
        external_inputs = int(external_inputs_field.get())
        external_outputs = int(external_outputs_field.get())
        user_inquiries = int(user_inquiries_field.get())
        files = int(files_field.get())
        interfaces = int(interfaces_field.get())

        # Complexity weights (simplified)
        external_inputs_weight = 4
        external_outputs_weight = 5
        user_inquiries_weight = 4
        files_weight = 7
        interfaces_weight = 5

        function_points = (external_inputs * external_inputs_weight +
                           external_outputs * external_outputs_weight +
                           user_inquiries * user_inquiries_weight +
                           files * files_weight +
                           interfaces * interfaces_weight)

        result_area_fpa.config(state=tk.NORMAL)
        result_area_fpa.delete(1.0, tk.END)
        result_area_fpa.insert(tk.END, f"Function Points (FPA) = {function_points}")
        result_area_fpa.config(state=tk.DISABLED)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for Function Point Analysis.")

# Setting up the main window
root = tk.Tk()
root.title("Software Metrics Analysis Tool")
root.geometry("800x750")
root.configure(bg="#f0f0f0")

# Tabbed Interface
tab_control = ttk.Notebook(root)

# Create tabs with a colorful background
tabs = {
    "LOC": "skyblue",
    "Agile Metrics": "lightgreen",
    "COCOMO": "lightcoral",
    "FPA": "lightgoldenrodyellow",
    "Cyclomatic Complexity": "lightpink",
    "Cognitive Complexity": "lavender"
}

# Store references to the tabs
tab_frames = {}

# Create and add tabs to the tab control
for tab_name, color in tabs.items():
    tab = tk.Frame(tab_control, bg=color)  # Use tk.Frame instead of ttk.Frame
    tab_control.add(tab, text=tab_name)
    tab_frames[tab_name] = tab  # Store the reference

tab_control.pack(expand=1, fill="both")

# Now, create widgets directly referencing the tab_frames dictionary
# LOC Tab Components
file_path_label = tk.Label(tab_frames["LOC"], text="Select a File:", bg="skyblue")
file_path_label.grid(row=0, column=0, padx=5, pady=5)

file_path_field = tk.Entry(tab_frames["LOC"], width=50)
file_path_field.grid(row=0, column=1, padx=5, pady=5)

file_select_button = tk.Button(tab_frames["LOC"], text="Browse", command=lambda: browse_file())
file_select_button.grid(row=0, column=2, padx=5, pady=5)

calculate_button_loc = tk.Button(tab_frames["LOC"], text="Calculate LOC", command=calculate_loc)
calculate_button_loc.grid(row=1, column=0, columnspan=3, padx=5, pady=5)

result_area_loc = tk.Text(tab_frames["LOC"], height=5, width=50, wrap=tk.WORD, state=tk.DISABLED)
result_area_loc.grid(row=2, column=0, columnspan=3, padx=5, pady=5)

# Function to browse file
def browse_file():
    file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    file_path_field.delete(0, tk.END)
    file_path_field.insert(0, file_path)

# LOC Tab Components
file_path_label = tk.Label(tab_frames["LOC"], text="Select a File:", bg="skyblue")
file_path_label.grid(row=0, column=0, padx=5, pady=5)

file_path_field = tk.Entry(tab_frames["LOC"], width=50)
file_path_field.grid(row=0, column=1, padx=5, pady=5)

file_select_button = tk.Button(tab_frames["LOC"], text="Browse", command=lambda: browse_file())
file_select_button.grid(row=0, column=2, padx=5, pady=5)

calculate_button_loc = tk.Button(tab_frames["LOC"], text="Calculate LOC", command=calculate_loc)
calculate_button_loc.grid(row=1, column=0, columnspan=3, padx=5, pady=5)

result_area_loc = tk.Text(tab_frames["LOC"], height=5, width=50, wrap=tk.WORD, state=tk.DISABLED)
result_area_loc.grid(row=2, column=0, columnspan=3, padx=5, pady=5)

# Agile Metrics Tab Components
cycle_time_label = tk.Label(tab_frames["Agile Metrics"], text="Cycle Time (days):", bg="lightgreen")
cycle_time_label.grid(row=0, column=0, padx=5, pady=5)
cycle_time_field = tk.Entry(tab_frames["Agile Metrics"])
cycle_time_field.grid(row=0, column=1, padx=5, pady=5)

lead_time_label = tk.Label(tab_frames["Agile Metrics"], text="Lead Time (days):", bg="lightgreen")
lead_time_label.grid(row=1, column=0, padx=5, pady=5)
lead_time_field = tk.Entry(tab_frames["Agile Metrics"])
lead_time_field.grid(row=1, column=1, padx=5, pady=5)

throughput_label = tk.Label(tab_frames["Agile Metrics"], text="Throughput:", bg="lightgreen")
throughput_label.grid(row=2, column=0, padx=5, pady=5)
throughput_field = tk.Entry(tab_frames["Agile Metrics"])
throughput_field.grid(row=2, column=1, padx=5, pady=5)

wip_label = tk.Label(tab_frames["Agile Metrics"], text="Work In Progress (WIP):", bg="lightgreen")
wip_label.grid(row=3, column=0, padx=5, pady=5)
wip_field = tk.Entry(tab_frames["Agile Metrics"])
wip_field.grid(row=3, column=1, padx=5, pady=5)

blocked_time_label = tk.Label(tab_frames["Agile Metrics"], text="Blocked Time (days):", bg="lightgreen")
blocked_time_label.grid(row=4, column=0, padx=5, pady=5)
blocked_time_field = tk.Entry(tab_frames["Agile Metrics"])
blocked_time_field.grid(row=4, column=1, padx=5, pady=5)

calculate_button_agile = tk.Button(tab_frames["Agile Metrics"], text="Calculate Agile Metrics", command=calculate_agile_metrics)
calculate_button_agile.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

result_area_agile = tk.Text(tab_frames["Agile Metrics"], height=10, width=50, wrap=tk.WORD, state=tk.DISABLED)
result_area_agile.grid(row=6, column=0, columnspan=2, padx=5, pady=5)

# Cyclomatic Complexity Tab Components
decisions_label = tk.Label(tab_frames["Cyclomatic Complexity"], text="Number of Decisions:", bg="lightpink")
decisions_label.grid(row=0, column=0, padx=5, pady=5)
decisions_field = tk.Entry(tab_frames["Cyclomatic Complexity"])
decisions_field.grid(row=0, column=1, padx=5, pady=5)

edges_label = tk.Label(tab_frames["Cyclomatic Complexity"], text="Number of Edges:", bg="lightpink")
edges_label.grid(row=1, column=0, padx=5, pady=5)
edges_field = tk.Entry(tab_frames["Cyclomatic Complexity"])
edges_field.grid(row=1, column=1, padx=5, pady=5)

nodes_label = tk.Label(tab_frames["Cyclomatic Complexity"], text="Number of Nodes:", bg="lightpink")
nodes_label.grid(row=2, column=0, padx=5, pady=5)
nodes_field = tk.Entry(tab_frames["Cyclomatic Complexity"])
nodes_field.grid(row=2, column=1, padx=5, pady=5)

calculate_button_cyclomatic = tk.Button(tab_frames["Cyclomatic Complexity"], text="Calculate Cyclomatic Complexity", command=calculate_cyclomatic_complexity)
calculate_button_cyclomatic.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

result_area_cyclomatic = tk.Text(tab_frames["Cyclomatic Complexity"], height=5, width=50, wrap=tk.WORD, state=tk.DISABLED)
result_area_cyclomatic.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

# Cognitive Complexity Tab Components
loops_label = tk.Label(tab_frames["Cognitive Complexity"], text="Number of Loops:", bg="lavender")
loops_label.grid(row=0, column=0, padx=5, pady=5)
loops_field = tk.Entry(tab_frames["Cognitive Complexity"])
loops_field.grid(row=0, column=1, padx=5, pady=5)

conditionals_label = tk.Label(tab_frames["Cognitive Complexity"], text="Number of Conditionals:", bg="lavender")
conditionals_label.grid(row=1, column=0, padx=5, pady=5)
conditionals_field = tk.Entry(tab_frames["Cognitive Complexity"])
conditionals_field.grid(row=1, column=1, padx=5, pady=5)

calculate_button_cognitive = tk.Button(tab_frames["Cognitive Complexity"], text="Calculate Cognitive Complexity", command=calculate_cognitive_complexity)
calculate_button_cognitive.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

result_area_cognitive = tk.Text(tab_frames["Cognitive Complexity"], height=5, width=50, wrap=tk.WORD, state=tk.DISABLED)
result_area_cognitive.grid(row=3, column=0, columnspan=2, padx=5, pady=5)

# COCOMO I Tab Components
loc_cocomo_label = tk.Label(tab_frames["COCOMO"], text="LOC for COCOMO I:", bg="lightcoral")
loc_cocomo_label.grid(row=0, column=0, padx=5, pady=5)
loc_cocomo_field = tk.Entry(tab_frames["COCOMO"])
loc_cocomo_field.grid(row=0, column=1, padx=5, pady=5)

calculate_button_cocomo1 = tk.Button(tab_frames["COCOMO"], text="Calculate COCOMO I", command=calculate_cocomo1)
calculate_button_cocomo1.grid(row=1, column=0, columnspan=2, padx=5, pady=5)

result_area_cocomo = tk.Text(tab_frames["COCOMO"], height=5, width=50, wrap=tk.WORD, state=tk.DISABLED)
result_area_cocomo.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

# COCOMO II Tab Components
scale_factor_label = tk.Label(tab_frames["COCOMO"], text="Scale Factor:", bg="lightcoral")
scale_factor_label.grid(row=1, column=0, padx=5, pady=5)
scale_factor_field = tk.Entry(tab_frames["COCOMO"])
scale_factor_field.grid(row=1, column=1, padx=5, pady=5)

calculate_button_cocomo2 = tk.Button(tab_frames["COCOMO"], text="Calculate COCOMO II", command=calculate_cocomo2)
calculate_button_cocomo2.grid(row=2, column=0, columnspan=2, padx=5, pady=5)

# Function Point Analysis Tab Components
external_inputs_label = tk.Label(tab_frames["FPA"], text="External Inputs:", bg="lightgoldenrodyellow")
external_inputs_label.grid(row=0, column=0, padx=5, pady=5)
external_inputs_field = tk.Entry(tab_frames["FPA"])
external_inputs_field.grid(row=0, column=1, padx=5, pady=5)

external_outputs_label = tk.Label(tab_frames["FPA"], text="External Outputs:", bg="lightgoldenrodyellow")
external_outputs_label.grid(row=1, column=0, padx=5, pady=5)
external_outputs_field = tk.Entry(tab_frames["FPA"])
external_outputs_field.grid(row=1, column=1, padx=5, pady=5)

user_inquiries_label = tk.Label(tab_frames["FPA"], text="User Inquiries:", bg="lightgoldenrodyellow")
user_inquiries_label.grid(row=2, column=0, padx=5, pady=5)
user_inquiries_field = tk.Entry(tab_frames["FPA"])
user_inquiries_field.grid(row=2, column=1, padx=5, pady=5)

files_label = tk.Label(tab_frames["FPA"], text="Files:", bg="lightgoldenrodyellow")
files_label.grid(row=3, column=0, padx=5, pady=5)
files_field = tk.Entry(tab_frames["FPA"])
files_field.grid(row=3, column=1, padx=5, pady=5)

interfaces_label = tk.Label(tab_frames["FPA"], text="Interfaces:", bg="lightgoldenrodyellow")
interfaces_label.grid(row=4, column=0, padx=5, pady=5)
interfaces_field = tk.Entry(tab_frames["FPA"])
interfaces_field.grid(row=4, column=1, padx=5, pady=5)

calculate_button_fpa = tk.Button(tab_frames["FPA"], text="Calculate FPA", command=calculate_fpa)
calculate_button_fpa.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

result_area_fpa = tk.Text(tab_frames["FPA"], height=5, width=50, wrap=tk.WORD, state=tk.DISABLED)
result_area_fpa.grid(row=6, column=0, columnspan=2, padx=5, pady=5)


# Start the main loop
root.mainloop()

# Function to create a Sprint Burndown Chart
def generate_burndown_chart():
    try:
        total_story_points = int(total_story_points_field.get())
        daily_remaining_points = list(map(int, daily_remaining_points_field.get().split(',')))

        if len(daily_remaining_points) < 2:
            raise ValueError("Provide at least 2 points for the progress data.")

        # Calculate days and ideal line
        days = list(range(1, len(daily_remaining_points) + 1))
        ideal_line = [total_story_points - (total_story_points / len(days)) * day for day in range(len(days))]

        # Create the plot
        figure, ax = plt.subplots(figsize=(5, 4))
        ax.plot(days, daily_remaining_points, label="Actual Progress", marker='o')
        ax.plot(days, ideal_line, label="Ideal Progress", linestyle='--')
        ax.set_title("Sprint Burndown Chart")
        ax.set_xlabel("Days")
        ax.set_ylabel("Remaining Story Points")
        ax.legend()

        # Embed the plot in the Tkinter window
        for widget in chart_frame.winfo_children():
            widget.destroy()  # Clear previous chart
        canvas = FigureCanvasTkAgg(figure, chart_frame)
        canvas.get_tk_widget().pack()
        canvas.draw()

        # Display progress percentage
        progress_percent = 100 - (daily_remaining_points[-1] / total_story_points * 100)
        progress_label.config(text=f"Sprint Progress: {progress_percent:.2f}%")

    except ValueError as e:
        messagebox.showerror("Invalid Input", f"Error: {str(e)}")
    except Exception as e:
        messagebox.showerror("Error", f"Unexpected error: {str(e)}")

def save_chart():
    try:
        file_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG Files", "*.png"), ("All Files", "*.*")])
        if file_path:
            figure.savefig(file_path)
            messagebox.showinfo("Success", f"Chart saved to {file_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save chart: {str(e)}")

# Main Window
root = tk.Tk()
root.title("Burndown Chart Tool")
root.geometry("700x500")

# Input Fields
frame = ttk.Frame(root)
frame.pack(pady=10)

total_story_points_label = ttk.Label(frame, text="Total Story Points:")
total_story_points_label.grid(row=0, column=0, padx=5, pady=5)
total_story_points_field = ttk.Entry(frame, width=10)
total_story_points_field.grid(row=0, column=1, padx=5, pady=5)

daily_remaining_points_label = ttk.Label(frame, text="Daily Remaining Points (comma-separated):")
daily_remaining_points_label.grid(row=1, column=0, padx=5, pady=5)
daily_remaining_points_field = ttk.Entry(frame, width=30)
daily_remaining_points_field.grid(row=1, column=1, padx=5, pady=5)

generate_button = ttk.Button(frame, text="Generate Chart", command=generate_burndown_chart)
generate_button.grid(row=2, column=0, columnspan=2, pady=10)

# Load the save icon
save_icon = Image.open("save_icon.png")  # Make sure the icon file is in the same directory or provide the full path
save_icon = save_icon.resize((20, 20), Image.LANCZOS)  # Resize the icon
save_icon_tk = ImageTk.PhotoImage(save_icon)

save_button = ttk.Button(frame, text="Save Chart", command=save_chart, image=save_icon_tk, compound='left')
save_button.grid(row=3, column=0, columnspan=2, pady=10)

# Chart Frame
chart_frame = ttk.LabelFrame(root, text="Burndown Chart")
chart_frame.pack(padx=10, pady=10, fill="both", expand=True)

# Sprint Progress
progress_label = ttk.Label(root, text="Sprint Progress: 0.00%")
progress_label.pack(pady=10)

root.mainloop()