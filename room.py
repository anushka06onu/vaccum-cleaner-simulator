class Room:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = [[False for _ in range(cols)] for _ in range(rows)]  # False = dirty, True = clean

    def clean_cell(self, x, y):
        self.grid[x][y] = True

    def is_clean(self, x, y):
        return self.grid[x][y]

    def in_bounds(self, x, y):
        return 0 <= x < self.rows and 0 <= y < self.cols