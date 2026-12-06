from flask import Flask, jsonify

app = Flask(__name__)

# sample data

resources = [
    "Python Notes",
    "Calculus Formula Sheet",
    "Physics Lab Manual"
]

events = [
    {
        "name": "Web Development Workshop",
        "venue": "SJT",
        "date": "10 Dec"
    },
    {
        "name": "Hackathon Orientation",
        "venue": "TT",
        "date": "15 Dec"
    }
]

lost_found = [
    {
        "item": "Water Bottle",
        "location": "Near SJT"
    }
]


@app.route("/")
def home():
    return jsonify({
        "project": "VIT Student Hub",
        "features": [
            "Resources",
            "Events",
            "Lost and Found"
        ]
    })


@app.route("/resources")
def get_resources():
    return jsonify(resources)


@app.route("/events")
def get_events():
    return jsonify(events)


@app.route("/lost-found")
def get_lost_found():
    return jsonify(lost_found)


if __name__ == "__main__":
    app.run(debug=True)