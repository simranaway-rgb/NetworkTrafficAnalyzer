import matplotlib.pyplot as plt
from data_store import traffic_stats

labels = ["TCP", "UDP", "ICMP"]

sizes = [
    traffic_stats["tcp"],
    traffic_stats["udp"],
    traffic_stats["icmp"]
]

# Prevent error when all values are 0
if sum(sizes) == 0:
    sizes = [1, 1, 1]

plt.figure(figsize=(6, 6))
plt.pie(
    sizes,
    labels=labels,
    autopct="%1.1f%%"
)

plt.title("Protocol Distribution")

plt.savefig("static/protocol_distribution.png")
plt.close()

print("Graph saved successfully!")