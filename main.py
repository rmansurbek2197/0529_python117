class Drone:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def get_position(self):
        return self.x, self.y

class PathFinder:
    def __init__(self, drone):
        self.drone = drone
        self.map = [[0 for _ in range(10)] for _ in range(10)]

    def find_path(self, target_x, target_y):
        visited = [[False for _ in range(10)] for _ in range(10)]
        queue = [(self.drone.x, self.drone.y, [])]
        while queue:
            x, y, path = queue.pop(0)
            if x == target_x and y == target_y:
                return path + [(x, y)]
            if visited[x][y]:
                continue
            visited[x][y] = True
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                new_x, new_y = x + dx, y + dy
                if 0 <= new_x < 10 and 0 <= new_y < 10 and self.map[new_x][new_y] == 0:
                    queue.append((new_x, new_y, path + [(x, y)]))
        return None

    def set_obstacle(self, x, y):
        self.map[x][y] = 1

    def clear_obstacle(self, x, y):
        self.map[x][y] = 0

drone = Drone(0, 0)
path_finder = PathFinder(drone)
path = path_finder.find_path(5, 5)
path_finder.set_obstacle(3, 3)
path_finder.clear_obstacle(3, 3)
new_path = path_finder.find_path(5, 5)
print(new_path) 
print(drone.get_position())
path_finder.set_obstacle(5, 5)
new_path = path_finder.find_path(5, 5)
print(new_path) 
drone.move(1, 1)
print(drone.get_position())
path_finder.clear_obstacle(5, 5)
new_path = path_finder.find_path(5, 5)
print(new_path)