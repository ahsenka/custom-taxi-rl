from custom_taxi.env import CustomTaxiEnv

env = CustomTaxiEnv()

state, info = env.reset()

print("Initial state:", state)
print("Decoded:", env.decode_state(state))
print("-" * 50)

actions = [0, 2, 2, 4, 5, 1, 3]

for i, action in enumerate(actions, start=1):
    next_state, reward, terminated, truncated, info = env.step(action)

    print(f"Step {i}")
    print("Action:", action)
    print("Next state:", next_state)
    print("Decoded:", env.decode_state(next_state))
    print("Reward:", reward)
    print("Terminated:", terminated)
    print("Truncated:", truncated)
    print("-" * 50)

    if terminated or truncated:
        break