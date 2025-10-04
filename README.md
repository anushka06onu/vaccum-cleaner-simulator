# Vacuum Cleaner Simulation

This project simulates a 32x32 room being cleaned by four vacuum cleaners that operate in a counter-clockwise manner. The simulation is interactive and visually appealing, utilizing the Pygame library for graphics and user interaction.

## Project Structure

```
vacuum_simulation
├── src
│   ├── main.py          # Entry point of the simulation
│   ├── vacuum.py        # Defines the Vacuum class
│   ├── room.py          # Defines the Room class
│   ├── ui.py            # Handles the user interface
│   └── types
│       └── index.py     # Exports custom types and constants
├── requirements.txt     # Lists project dependencies
└── README.md            # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd vacuum_simulation
   ```

2. **Install dependencies:**
   Ensure you have Python installed, then run:
   ```
   pip install -r requirements.txt
   ```

3. **Run the simulation:**
   Execute the main script:
   ```
   python src/main.py
   ```

## Usage

- The simulation window will open, displaying the room grid and vacuum cleaners.
- The vacuum cleaners will automatically start cleaning the room in a counter-clockwise direction.
- You can close the simulation window to exit.

## Overview

The simulation features:
- A grid representing the room, where each cell can be either clean or dirty.
- Four vacuum cleaners that move around the grid, cleaning cells as they go.
- An interactive user interface that visually represents the cleaning process.

Feel free to explore and modify the code to enhance the simulation or add new features!