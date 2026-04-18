import networkx as nx
import folium
import webbrowser
from tkinter import *
from tkinter import ttk

# Graph
G = nx.Graph()
G.add_weighted_edges_from([
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('B', 'C', 1),
    ('B', 'D', 5),
    ('C', 'D', 8),
    ('C', 'E', 10),
    ('D', 'E', 2)
])

# Locations
locations = {
    "A": [21.1458, 79.0882],
    "B": [21.1558, 79.0982],
    "C": [21.1658, 79.0782],
    "D": [21.1358, 79.0682],
    "E": [21.1258, 79.0582]
}

# Function
def find_route():
    start = start_var.get()
    end = end_var.get()

    if start == end:
        result_label.config(text="Start and Destination cannot be same", fg="red")
        return

    try:
        path = nx.shortest_path(G, start, end, weight='weight')
        distance = nx.shortest_path_length(G, start, end, weight='weight')

        result_label.config(
            text=f"Path: {' → '.join(path)} | Distance: {distance}",
            fg="green"
        )

        # Create map
        m = folium.Map(location=[21.1458, 79.0882], zoom_start=13)

        for node in locations:
            folium.Marker(locations[node], tooltip=node).add_to(m)

        path_coords = [locations[node] for node in path]
        folium.PolyLine(path_coords, color="blue", weight=5).add_to(m)

        m.save("map.html")

        # Auto open map
        webbrowser.open("map.html")

    except:
        result_label.config(text="Error occurred", fg="red")

# GUI
root = Tk()
root.title("Smart Route Optimizer")
root.geometry("420x320")
root.configure(bg="#1e1e1e")

Label(root, text="Smart Route Optimization",
      font=("Arial", 16, "bold"),
      bg="#1e1e1e", fg="white").pack(pady=15)

# Dropdown values
options = ["A", "B", "C", "D", "E"]

Label(root, text="Select Start:",
      bg="#1e1e1e", fg="white").pack()

start_var = StringVar()
start_box = ttk.Combobox(root, textvariable=start_var, values=options)
start_box.pack(pady=5)

Label(root, text="Select Destination:",
      bg="#1e1e1e", fg="white").pack()

end_var = StringVar()
end_box = ttk.Combobox(root, textvariable=end_var, values=options)
end_box.pack(pady=5)

Button(root, text="Find Route",
       command=find_route,
       bg="#4CAF50", fg="white",
       font=("Arial", 10, "bold")).pack(pady=15)

result_label = Label(root, text="",
                     bg="#1e1e1e", fg="white")
result_label.pack(pady=10)

root.mainloop()