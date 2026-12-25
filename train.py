import numpy as np
import gym
import random

# Create FrozenLake environment
env = gym.make("FrozenLake-v1", is_slippery=True)

# Initialize Q-table
state_size = env.observation_space.n
action_size = env.action_space.n
q_table = np.zeros((state_size, action_size))

# Hyperparameters
total_episodes = 10000
learning_rate = 0.8
discount_rate = 0.95
exploration_rate = 1.0
max_exploration_rate = 1.0
min_exploration_rate = 0.01
exploration_decay_rate = 0.001

# Training loop
for episode in range(total_episodes):
    state = env.reset()[0]
    done = False

    while not done:
        # Exploration vs Exploitation
        if random.uniform(0, 1) < exploration_rate:
            action = env.action_space.sample()
        else:
            action = np.argmax(q_table[state, :])
        
        new_state, reward, done, _, _ = env.step(action)

        # Q-Learning update
        q_table[state, action] = q_table[state, action] + learning_rate * (
            reward + discount_rate * np.max(q_table[new_state, :]) - q_table[state, action]
        )

        state = new_state

    # Decay exploration rate
    exploration_rate = min_exploration_rate + (max_exploration_rate - min_exploration_rate) *         np.exp(-exploration_decay_rate * episode)

print("Training complete!\n")
np.save("q_table.npy", q_table)
