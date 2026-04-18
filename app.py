from flask import Flask, render_template, request
import networkx as nx
import folium

app = Flask(__name__)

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

locations = {
    "A": [21.1458, 79.0882],
    "B": [21.1558, 79.0982],
    "C": [21.1658, 79.0782],
    "D": [21.1358, 79.0682],
    "E": [21.1258, 79.0582]
}

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        start = request.form["start"]
        end = request.form["end"]

        path = nx.shortest_path(G, start, end, weight='weight')
        distance = nx.shortest_path_length(G, start, end, weight='weight')

        result = f"Path: {' → '.join(path)} | Distance: {distance}"

        # Create map
        m = folium.Map(location=[21.1458, 79.0882], zoom_start=13)

        for node in locations:
            folium.Marker(locations[node], tooltip=node).add_to(m)

        path_coords = [locations[node] for node in path]
        folium.PolyLine(path_coords, color="blue", weight=5).add_to(m)

        m.save("static/map.html")

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)