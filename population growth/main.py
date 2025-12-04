import matplotlib.pyplot as plt
import sys

sys.path.append(r"C:\Users\dell\OneDrive\Desktop\projects\useful_functions")

import tools    # this works anyway


def growth_next_step(k, _t_delta, _p):
    dp = (1 - k * _p) * _p
    _p += dp * _t_delta

    return _p


TIME_LIMIT = 12
K = 0.001

p = 10
timestamp = 0
p_list = []
timestamp_list = []
t_delta = 0.2

p_list.append(p)
timestamp_list.append(timestamp)

while timestamp < TIME_LIMIT:
    p = growth_next_step(K, t_delta, p)
    p_list.append(p)
    timestamp += t_delta
    timestamp_list.append(timestamp)

for t, _p in zip(timestamp_list, p_list):
    print(f"{t}\t\t\t\t{_p}")

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(timestamp_list, p_list)
tools.decorate_graph("Time", "Population", fig, ax)
plt.show()

