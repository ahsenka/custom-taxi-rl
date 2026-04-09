from custom_taxi.env import CustomTaxiEnv

env = CustomTaxiEnv()

# Manuel başlangıç durumu kuruyoruz:
# Taxi -> (0,0)
# Passenger -> W = index 4 = (2,2)
# Destination -> B = index 3 = (5,5)
env.taxi_row = 0
env.taxi_col = 0
env.passenger_location = 4
env.destination = 3

print("INITIAL")
print(env.render())

# Plan:
# (0,0) -> (2,2) git
# pickup
# (2,2) -> (5,5) git
# dropoff

actions = [
    0, 0,      # south, south
    2, 2,      # east, east
    4,         # pickup
    0, 0, 0,   # south, south, south
    2, 2, 2,   # east, east, east
    5          # dropoff
]

action_names = {
    0: "south",
    1: "north",
    2: "east",
    3: "west",
    4: "pickup",
    5: "dropoff",
}

for i, action in enumerate(actions, start=1):
    next_state, reward, terminated, truncated, info = env.step(action)

    print(f"\nSTEP {i} | Action={action} ({action_names[action]}) | Reward={reward}")
    print(env.render())

    if terminated or truncated:
        print("\nEpisode finished successfully.")
        print("Terminated:", terminated)
        print("Truncated:", truncated)
        break