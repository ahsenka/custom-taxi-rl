import random
import gymnasium as gym
from gymnasium import spaces


class CustomTaxiEnv(gym.Env):
    metadata = {"render_modes": ["ansi"]}

    def __init__(self):
        super().__init__()

        self.grid_size = 6
        self.num_locations = 5
        self.passenger_states = self.num_locations + 1  # 5 nokta + taksinin içi
        self.in_taxi_state = self.num_locations  # 5

       
        self.locations = {
            "R": (0, 0),
            "G": (0, 5),
            "Y": (5, 0),
            "B": (5, 5),
            "W": (2, 2),
        }

        self.location_names = list(self.locations.keys())
        self.location_coords = list(self.locations.values())

        self.action_space = spaces.Discrete(6)


        self.observation_space = spaces.Discrete(
            self.grid_size * self.grid_size * self.passenger_states * self.num_locations
        )

        self.taxi_row = 0
        self.taxi_col = 0
        self.passenger_location = 0
        self.destination = 0

    def encode_state(self, taxi_row: int, taxi_col: int, passenger_location: int, destination: int) -> int:
        state = taxi_row
        state = state * self.grid_size + taxi_col
        state = state * self.passenger_states + passenger_location
        state = state * self.num_locations + destination
        return state

    def decode_state(self, state: int):
        destination = state % self.num_locations
        state = state // self.num_locations

        passenger_location = state % self.passenger_states
        state = state // self.passenger_states

        taxi_col = state % self.grid_size
        state = state // self.grid_size

        taxi_row = state

        return taxi_row, taxi_col, passenger_location, destination

    def get_state(self) -> int:
        return self.encode_state(
            self.taxi_row,
            self.taxi_col,
            self.passenger_location,
            self.destination,
        )

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        self.taxi_row = random.randint(0, self.grid_size - 1)
        self.taxi_col = random.randint(0, self.grid_size - 1)

        # yolcu başlangıçta 5 özel noktadan birinde olsun
        self.passenger_location = random.randint(0, self.num_locations - 1)

        # hedef, yolcunun bulunduğu yerle aynı olmasın
        self.destination = random.randint(0, self.num_locations - 1)
        while self.destination == self.passenger_location:
            self.destination = random.randint(0, self.num_locations - 1)

        state = self.get_state()
        info = {}

        return state, info

    def step(self, action: int):
        reward = -1
        terminated = False
        truncated = False

        # south
        if action == 0:
            if self.taxi_row < self.grid_size - 1:
                self.taxi_row += 1

        # north
        elif action == 1:
            if self.taxi_row > 0:
                self.taxi_row -= 1

        # east
        elif action == 2:
            if self.taxi_col < self.grid_size - 1:
                self.taxi_col += 1

        # west
        elif action == 3:
            if self.taxi_col > 0:
                self.taxi_col -= 1

        # pickup
        elif action == 4:
            if self.passenger_location != self.in_taxi_state:
                passenger_row, passenger_col = self.location_coords[self.passenger_location]

                if self.taxi_row == passenger_row and self.taxi_col == passenger_col:
                    self.passenger_location = self.in_taxi_state
                else:
                    reward = -10
            else:
                reward = -10

        # dropoff
        elif action == 5:
            if self.passenger_location == self.in_taxi_state:
                dest_row, dest_col = self.location_coords[self.destination]

                if self.taxi_row == dest_row and self.taxi_col == dest_col:
                    self.passenger_location = self.destination
                    reward = 20
                    terminated = True
                else:
                    reward = -10
            else:
                reward = -10

        state = self.get_state()
        info = {}

        return state, reward, terminated, truncated, info
    
    def render(self):
        grid = [["." for _ in range(self.grid_size)] for _ in range(self.grid_size)]

        
        for idx, (name, (row, col)) in enumerate(self.locations.items()):
            grid[row][col] = name

    
        dest_row, dest_col = self.location_coords[self.destination]
        grid[dest_row][dest_col] = f"D({self.location_names[self.destination]})"

       
        if self.passenger_location != self.in_taxi_state:
            p_row, p_col = self.location_coords[self.passenger_location]
            grid[p_row][p_col] = f"P({self.location_names[self.passenger_location]})"

     
        if self.passenger_location == self.in_taxi_state:
            grid[self.taxi_row][self.taxi_col] = "T(P)"
        else:
            grid[self.taxi_row][self.taxi_col] = "T"

        lines = []
        lines.append("=" * 40)
        lines.append(f"Taxi position    : ({self.taxi_row}, {self.taxi_col})")
        lines.append(f"Passenger state  : {self.passenger_location}")
        lines.append(f"Destination      : {self.destination} ({self.location_names[self.destination]})")
        lines.append("=" * 40)

        for row in grid:
            lines.append(" ".join(f"{cell:>6}" for cell in row))

        lines.append("=" * 40)

        return "\n".join(lines)