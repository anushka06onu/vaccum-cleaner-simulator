# Directions counter-clockwise: N, W, S, E
DIRS = [(-1, 0), (0, -1), (1, 0), (0, 1)]

class Vacuum:
    def __init__(self, x, y, direction, room, color_idx):
        self.x = x
        self.y = y
        self.direction = direction  # 0=N, 1=W, 2=S, 3=E
        self.room = room
        self.color_idx = color_idx

    def clean(self):
        self.room.clean_cell(self.x, self.y)

    def move(self):
        for _ in range(4):  # Try all directions counter-clockwise
            dx, dy = DIRS[self.direction]
            nx, ny = self.x + dx, self.y + dy
            if self.room.in_bounds(nx, ny) and not self.room.is_clean(nx, ny):
                self.x, self.y = nx, ny
                return
            else:
                self.direction = (self.direction + 1) % 4  # Turn counter-clockwise
        # If all directions are blocked or clean, stay in place