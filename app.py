from flask import Flask, render_template
from data_store import (
    traffic_stats,
    top_talkers,
    alerts,
    recent_packets
)

from sniffer import start_sniffer
import threading

app = Flask(__name__)

# Start packet sniffer in background

sniffer_thread = threading.Thread(
    target=start_sniffer,
    daemon=True
)

sniffer_thread.start()


@app.route("/")
def dashboard():

    # Top Talkers

    sorted_ips = sorted(
        top_talkers.items(),
        key=lambda x: x[1],
        reverse=True
    )

    # Read Traffic Logs

    try:

        with open("traffic_log.txt", "r") as file:
            logs = file.readlines()

        logs = logs[-20:]
        logs.reverse()

    except FileNotFoundError:

        logs = []

    # Read Report

    try:

        with open("report.txt", "r") as file:
            report_content = file.read()

    except FileNotFoundError:

        report_content = "Report not generated yet."

    return render_template(
        "dashboard.html",
        stats=traffic_stats,
        talkers=sorted_ips[:5],
        alerts=alerts,
        recent_packets=recent_packets,
        logs=logs,
        report_content=report_content
    )


if __name__ == "__main__":

    app.run(
        debug=False,
        host="0.0.0.0",
        port=5000
    )