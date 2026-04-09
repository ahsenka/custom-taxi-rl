import numpy as np
import matplotlib.pyplot as plt

from custom_taxi.env import CustomTaxiEnv

env = CustomTaxiEnv()
q_table = np.load("q_table.npy")

test_episodes = 200
max_steps = 200

success_count = 0
episode_rewards = []
episode_steps = []
success_flags = []

for episode in range(test_episodes):
    state, info = env.reset()
    total_reward = 0
    success = 0

    for step in range(max_steps):
        action = int(np.argmax(q_table[state]))
        new_state, reward, terminated, truncated, info = env.step(action)

        state = new_state
        total_reward += reward

        if terminated:
            success_count += 1
            success = 1
            episode_steps.append(step + 1)
            break

        if truncated:
            episode_steps.append(step + 1)
            break
    else:
        episode_steps.append(max_steps)

    success_flags.append(success)
    episode_rewards.append(total_reward)

env.close()

success_rate = success_count / test_episodes * 100
avg_reward = np.mean(episode_rewards)
avg_steps = np.mean(episode_steps)

print("=== Evaluation Results ===")
print(f"Test episodes   : {test_episodes}")
print(f"Success count   : {success_count}")
print(f"Success rate    : {success_rate:.2f}%")
print(f"Average reward  : {avg_reward:.2f}")
print(f"Average steps   : {avg_steps:.2f}")

with open("evaluation_summary.txt", "w", encoding="utf-8") as f:
    f.write("=== Evaluation Results ===\n")
    f.write(f"Test episodes   : {test_episodes}\n")
    f.write(f"Success count   : {success_count}\n")
    f.write(f"Success rate    : {success_rate:.2f}%\n")
    f.write(f"Average reward  : {avg_reward:.2f}\n")
    f.write(f"Average steps   : {avg_steps:.2f}\n")

running_success = []
for i in range(len(success_flags)):
    running_success.append(np.mean(success_flags[: i + 1]) * 100)

plt.figure(figsize=(10, 5))
plt.plot(running_success)
plt.title("Evaluation Success Rate Progress")
plt.xlabel("Episode")
plt.ylabel("Success Rate (%)")
plt.grid(True)
plt.tight_layout()
plt.savefig("evaluation_success_rate.png")
plt.show()

print("Evaluation graph saved as evaluation_success_rate.png")
print("Evaluation summary saved as evaluation_summary.txt")