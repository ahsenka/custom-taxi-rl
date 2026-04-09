from custom_taxi.env import CustomTaxiEnv

env = CustomTaxiEnv()

state, info = env.reset()

print("Initial encoded state:", state)
print("Observation space:", env.observation_space)
print("Action space:", env.action_space)

decoded = env.decode_state(state)
print("Decoded state:", decoded)

print("Locations:")
for i, (name, coord) in enumerate(env.locations.items()):
    print(f"{i} -> {name}: {coord}")