import gymnasium as gym

env = gym.make("Taxi-v3")

def decode_state(state: int):
    destination = state % 4
    state = state // 4

    passenger_location = state % 5
    state = state // 5

    taxi_col = state % 5
    state = state // 5

    taxi_row = state

    return taxi_row, taxi_col, passenger_location, destination


def encode_state(taxi_row: int, taxi_col: int, passenger_location: int, destination: int):
    state = taxi_row
    state = state * 5 + taxi_col
    state = state * 5 + passenger_location
    state = state * 4 + destination
    return state


obs, info = env.reset(seed=42)

print("Original encoded state:", obs)

decoded = decode_state(obs)
print("Decoded:", decoded)

encoded_again = encode_state(*decoded)
print("Encoded again:", encoded_again)

print("Same state?", obs == encoded_again)

env.close()