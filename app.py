
from flask import Flask, render_template_string, request, send_file
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import io

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Exponential Growth & Decay Applets</title>
    <style>
        body { font-family: Arial, sans-serif; background:#f5f7fb; padding:30px; }
        h1 { text-align:center; }
        .card { background:white; padding:20px; border-radius:10px; max-width:700px; margin:auto; box-shadow:0 4px 12px rgba(0,0,0,0.1); }
        label { font-weight:bold; }
        input, select { width:100%; padding:8px; margin-bottom:12px; }
        button { padding:10px; width:100%; background:#4f46e5; color:white; border:none; border-radius:6px; }
        img { max-width:100%; margin-top:20px; }
    </style>
</head>
<body>
    <h1>📈 Exponential Growth & Decay Applets</h1>
    <div class="card">
        <form method="post">
            <label>Choose a Project</label>
            <select name="project">
                {% for p in projects %}
                    <option value="{{p}}" {% if p==project %}selected{% endif %}>{{p}}</option>
                {% endfor %}
            </select>

            <label>Initial Value</label>
            <input type="number" step="any" name="initial" value="{{initial}}">

            <label>Rate (negative = decay)</label>
            <input type="number" step="any" name="rate" value="{{rate}}">

            <label>Time</label>
            <input type="number" step="any" name="time" value="{{time}}">

            <button type="submit">Generate Model</button>
        </form>

        {% if plot %}
            <h3>Model: y = a · e<sup>kt</sup></h3>
            <p>a = {{initial}}, k = {{rate}}</p>
            <img src="data:image/png;base64,{{plot}}">
            <br><br>
            <a href="/download_csv">Download CSV</a> |
            <a href="/download_png">Download PNG</a>
        {% endif %}
    </div>
</body>
</html>
'''

projects = [
    "Akeylah Evans – Energy Decay",
    "Zaire McConnell – Savings Growth",
    "Tyler Brito – Heart Rate Recovery",
    "Autumn Cortez-Clark – Production Model",
    "Raven Brown – Clientele Growth",
    "Siron Barker – Strength Recovery",
    "Fajr Nurideen – Food Cooling",
    "Temilayo Adesetan – Revenue Model",
    "Samory Fleming – Shooting Accuracy",
    "Nylah Harris – Knitting Output",
    "Osmar Martinez – Metal Strength",
    "Vanessa Veintimilla – Stamina Decay",
    "Lorkysha Jeantinor – Attendance Growth",
    "Brandon Yuquilema – Views Growth",
    "Cadiel Dyall – Bacteria Model",
    "Wendy Vicente – Medication Decay"
]

last_df = None
last_fig = None

@app.route("/", methods=["GET", "POST"])
def index():
    global last_df, last_fig
    plot = None
    project = projects[0]
    initial, rate, time = 100, -0.1, 10

    if request.method == "POST":
        project = request.form["project"]
        initial = float(request.form["initial"])
        rate = float(request.form["rate"])
        time = float(request.form["time"])

        t = np.linspace(0, time, 200)
        y = initial * np.exp(rate * t)

        last_df = pd.DataFrame({"Time": t, "Value": y})

        fig, ax = plt.subplots()
        ax.plot(t, y)
        ax.set_title(project)
        ax.set_xlabel("Time")
        ax.set_ylabel("Value")

        buf = io.BytesIO()
        plt.savefig(buf, format="png")
        buf.seek(0)
        last_fig = buf
        plot = buf.getvalue().encode("base64").decode("utf-8")

    return render_template_string(
        HTML,
        projects=projects,
        project=project,
        initial=initial,
        rate=rate,
        time=time,
        plot=plot
    )

@app.route("/download_csv")
def download_csv():
    return send_file(
        io.BytesIO(last_df.to_csv(index=False).encode()),
        mimetype="text/csv",
        as_attachment=True,
        download_name="model.csv"
    )

@app.route("/download_png")
def download_png():
    return send_file(
        last_fig,
        mimetype="image/png",
        as_attachment=True,
        download_name="graph.png"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
