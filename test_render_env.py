from custom_taxi.env import CustomTaxiEnv

env = CustomTaxiEnv()

state, info = env.reset()

print("INITIAL GRID")
print(env.render())

actions = [0, 2, 2, 4, 5, 1, 3]

for i, action in enumerate(actions, start=1):
    next_state, reward, terminated, truncated, info = env.step(action)

    print(f"\nSTEP {i} | Action={action} | Reward={reward}")
    print(env.render())

    if terminated or truncated:
        print("Episode finished.")
        break