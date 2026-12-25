import numpy as np
import gym

# Load the trained q_table
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

q_table = np.load("q_table.npy")

total_test_episodes = 10
env = gym.make("FrozenLake-v1", render_mode="ansi")  # Change to 'ansi' for text-based rendering

for episode in range(total_test_episodes):
    state = env.reset()[0]
    done = False
    print(f"\nEPISODE {episode + 1}")

    while not done:
        action = np.argmax(q_table[state, :])  # Choose the best action based on the q_table
        new_state, reward, done, _, _ = env.step(action)
        state = new_state

env.close()
