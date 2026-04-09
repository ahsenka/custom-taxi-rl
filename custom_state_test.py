GRID_SIZE = 6
NUM_LOCATIONS = 5
PASSENGER_STATES = NUM_LOCATIONS + 1  # 5 lokasyon + taksinin içi


def encode_state(taxi_row: int, taxi_col: int, passenger_location: int, destination: int) -> int:
    state = taxi_row
    state = state * GRID_SIZE + taxi_col
    state = state * PASSENGER_STATES + passenger_location
    state = state * NUM_LOCATIONS + destination
    return state


def decode_state(state: int):
    destination = state % NUM_LOCATIONS
    state = state // NUM_LOCATIONS

    passenger_location = state % PASSENGER_STATES
    state = state // PASSENGER_STATES

    taxi_col = state % GRID_SIZE
    state = state // GRID_SIZE

    taxi_row = state

    return taxi_row, taxi_col, passenger_location, destination


# test örneği
sample = (4, 2, 3, 1)

encoded = encode_state(*sample)
decoded = decode_state(encoded)

print("Original tuple:", sample)
print("Encoded state:", encoded)
print("Decoded tuple:", decoded)
print("Same?", sample == decoded)

print("Total possible states:", GRID_SIZE * GRID_SIZE * PASSENGER_STATES * NUM_LOCATIONS)