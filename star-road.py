class GraphAdjList:
    def __init__(self):
        self.graph = {}

    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, vertex1, vertex2, directed=False):
        if vertex1 not in self.graph:
            self.add_vertex(vertex1)
        if vertex2 not in self.graph:
            self.add_vertex(vertex2)

        self.graph[vertex1].append(vertex2)
        if not directed:
            self.graph[vertex2].append(vertex1)

    def get_neighbors(self, vertex):
        return self.graph.get(vertex, [])

    def find_all_paths(self, start_vertex, target=None):
        """
        Finds all possible paths from start_vertex to all other vertices (or to a specific target).
        Returns a dictionary where keys are destination vertices and values are lists of paths.
        Each path is a list of vertices.
        """

        def dfs(current, target, path, paths_dict, visited):
            # If target is specified and we reached it, only store paths to target
            if target is not None and current == target:
                paths_dict[current] = paths_dict.get(current, []) + [path[:]]
                return

            # If no target specified, store all paths
            if target is None and current != start_vertex:
                paths_dict[current] = paths_dict.get(current, []) + [path[:]]

            # Visit all neighbors
            for neighbor in self.graph[current]:
                if neighbor not in visited:  # Avoid cycles
                    visited.add(neighbor)
                    path.append(neighbor)
                    dfs(neighbor, target, path, paths_dict, visited)
                    path.pop()  # Backtrack
                    visited.remove(neighbor)

        paths_dict = {}
        visited = {start_vertex}
        dfs(start_vertex, target, [start_vertex], paths_dict, visited)
        return paths_dict

g = GraphAdjList()

restaurants = {}
min_rating = 10000000000
min_rating_restaurant = None
max_rating = 0
max_rating_restaurant = None
num_inputs = int(input())
ratings = input().split()
for index, rating in enumerate(ratings):
    rating = int(rating)
    restaurants[index + 1] = rating
    if rating < min_rating:
        min_rating = rating
        min_rating_restaurant = index + 1
    if rating > max_rating:
        max_rating = rating
        max_rating_restaurant = index + 1

if min_rating == max_rating:
    print(1)
else:
    for _ in range(num_inputs - 1):
        edges = input()
        edges = edges.split()
        g.add_edge(int(edges[0]), int(edges[1]))

    mins = []
    maxes = []
    for key, value in restaurants.items():
        if value == min_rating:
            mins.append(key)
        if value == max_rating:
            maxes.append(key)

    max_hit = 0
    for min_restaurant in mins:
        paths = g.find_all_paths(min_restaurant)
        currently_hit = 1
        for i in range(len(paths[max_rating_restaurant][0]) - 1):
            if restaurants[paths[max_rating_restaurant][0][i]] < restaurants[paths[max_rating_restaurant][0][i + 1]]:
                currently_hit += 1
        if currently_hit > max_hit:
            max_hit = currently_hit

        for path in paths:
            currently_hit = 1
            if path == max_rating_restaurant:
                continue
            if len(paths[path][0]) < max_hit - 1:
                continue
            for i in range(len(paths[path][0]) - 1):
                if restaurants[paths[path][0][i]] <  restaurants[paths[path][0][i + 1]]:
                    currently_hit += 1
            if currently_hit > max_hit:
                max_hit = currently_hit



    print(max_hit)