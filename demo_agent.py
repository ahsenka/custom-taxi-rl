import numpy as np
from custom_taxi.env import CustomTaxiEnv

env = CustomTaxiEnv()
q_table = np.load("q_table.npy")

state, info = env.reset()

action_names = {
    0: "south",
    1: "north",
    2: "east",
    3: "west",
    4: "pickup",
    5: "dropoff",
}

print("=== DEMO START ===")
print(env.render())

max_steps = 100

for step in range(1, max_steps + 1):
    action = int(np.argmax(q_table[state]))
    next_state, reward, terminated, truncated, info = env.step(action)

    print(f"\nSTEP {step}")
    print(f"Action : {action} ({action_names[action]})")
    print(f"Reward : {reward}")
    print(env.render())

    state = next_state

    if terminated or truncated:
        print("\n=== DEMO FINISHED ===")
        print("Terminated:", terminated)
        print("Truncated :", truncated)
        break

env.close()