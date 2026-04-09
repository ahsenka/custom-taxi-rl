import numpy as np
import matplotlib.pyplot as plt

from custom_taxi.env import CustomTaxiEnv


env = CustomTaxiEnv()

state_size = env.observation_space.n
action_size = env.action_space.n

q_table = np.zeros((state_size, action_size))

# Hyperparameters
episodes = 10000
max_steps = 300

learning_rate = 0.1
discount_rate = 0.99

epsilon = 1.0
epsilon_decay = 0.999
epsilon_min = 0.01

episode_rewards = []

for episode in range(episodes):
    state, info = env.reset()
    total_reward = 0

    for step in range(max_steps):
        # epsilon-greedy
        if np.random.rand() < epsilon:
            action = env.action_space.sample()
        else:
            action = np.argmax(q_table[state])

        new_state, reward, terminated, truncated, info = env.step(action)

        # Q-learning update
        q_table[state, action] = q_table[state, action] + learning_rate * (
            reward + discount_rate * np.max(q_table[new_state]) - q_table[state, action]
        )

        state = new_state
        total_reward += reward

        if terminated or truncated:
            break

    episode_rewards.append(total_reward)

    # epsilon azalt
    epsilon = max(epsilon_min, epsilon * epsilon_decay)

    if (episode + 1) % 500 == 0:
        avg_last_100 = np.mean(episode_rewards[-100:])
        print(
            f"Episode {episode + 1}/{episodes} | "
            f"Avg Reward (last 100): {avg_last_100:.2f} | "
            f"Epsilon: {epsilon:.4f}"
        )

env.close()

# Q-table kaydet
np.save("q_table.npy", q_table)
print("\nQ-table saved as q_table.npy")

# Reward grafiği için moving average
window_size = 100
moving_avg = []

for i in range(len(episode_rewards)):
    start_index = max(0, i - window_size + 1)
    avg_reward = np.mean(episode_rewards[start_index:i + 1])
    moving_avg.append(avg_reward)

plt.figure(figsize=(10, 5))
plt.plot(moving_avg)
plt.title("Training Rewards (Moving Average)")
plt.xlabel("Episode")
plt.ylabel("Average Reward")
plt.grid(True)
plt.tight_layout()
plt.savefig("training_rewards.png")
plt.show()

print("Training graph saved as training_rewards.png")