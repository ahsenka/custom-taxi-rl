import gymnasium as gym

env = gym.make("Taxi-v3")

obs, info = env.reset(seed=42)

print("İlk state:", obs)
print("Action space:", env.action_space)
print("Observation space:", env.observation_space)

for step in range(10):
    action = env.action_space.sample()
    next_obs, reward, terminated, truncated, info = env.step(action)

    print(
        f"Step={step + 1}, Action={action}, NextState={next_obs}, Reward={reward}, "
        f"Terminated={terminated}, Truncated={truncated}"
    )

    if terminated or truncated:
        obs, info = env.reset()
    else:
        obs = next_obs

env.close()