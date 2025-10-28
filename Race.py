import time
import random

players = ["A", "B", "C"]
positions = {p: 0 for p in players}

while max(positions.values()) < 10:
    for p in players:
        positions[p] += random.randint(0, 2)
        print(p, "🏁" + "=" * positions[p])
    print("-" * 20)
    time.sleep(0.5)
    print("\033c", end="")  # clears the screen

winner = max(positions, key=positions.get)
print(f"Winner: {winner}!")
