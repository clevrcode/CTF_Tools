import time
from datetime import datetime, timedelta

def timeit(func, *args, **kwargs):
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    print(f"Elapsed time: {elapsed:.6f} seconds")
    return result

# -----------------------------
# Decorator
# -----------------------------

def timer_dec(base_fn):
    def enhanced_fn(*args, **kwargs):
        start = time.perf_counter()
        result = base_fn(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Elapsed time: {elapsed:.6f} seconds")
        return result
    return enhanced_fn

# -----------------------------
# Grid class
# -----------------------------

class AccessError(Exception):
    """ Raised when attempting to overwrite of non mutable grid """
    def __init__(self):
        super().__init__("Attempt to modifiy unmutable grid.")
    pass
class RestoreError(Exception):
    """ Raised when attempting to overwrite of non mutable grid """
    def __init__(self):
        super().__init__("Attempt to restore grid with different size grid.")
    pass

class Grid:
    def __init__(self, data: list, mutable=False):
        self.grid = []
        self.mutable = mutable
        for line in data:
            if mutable:
                self.grid.append([c for c in line])
            else:
                self.grid.append(line)
        self.width = len(self.grid[0])
        self.height = len(self.grid)

    def size(self):
        return (self.width, self.height)

    def getWidth(self):
        return self.width
    def getHeight(self):
        return self.height

    def pointInGrid(self, p):
        x,y = p
        return 0 <= x < self.width and 0 <= y < self.height

    def at(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self.grid[y][x]
        else:
            raise IndexError

    def set(self, x, y, v):
        if self.mutable:
            if 0 <= x < self.width and 0 <= y < self.height:
                self.grid[y][x] = v
            else:
                raise IndexError
        else:
            raise TypeError

    def copy(self):
        return self.grid.copy()
    def restore(self, g):
        if len(g) == self.height and len(g[0]) == self.width:
            self.grid = g
            return
        raise 

    # Count the number of 'c' items in the grid
    def count(self, c):
        count = 0
        for y,row in enumerate(self.grid):
            count += row.count(c)
        return count




if __name__ == "__main__":
    @timer_dec
    def make_coffee():
        print("Making coffee...")
        time.sleep(1)
        print("Coffe ready!")
        return f"Drink coffe by {datetime.now() + timedelta(minutes=30)}"
    print(make_coffee())

