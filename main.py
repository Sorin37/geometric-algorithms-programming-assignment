import random
from enum import IntEnum
from dataclasses import dataclass
import heapq
from bintrees import RBTree
import time
from tqdm import tqdm

# generates n points (particles)
# generates m points (houses)
# uses seed for rng so tests are the same between runs
def generate_instance(n, m, min_coord, max_coord, d, seed = 0):
    random.seed(seed)

    # generate particles
    x_values_particles = []
    y_values_particles = []
    for _ in range(n):
        x_values_particles.append(random.randint(min_coord, max_coord))
        y_values_particles.append(random.randint(min_coord, max_coord))

    # generate houses
    x_values_houses = []
    y_values_houses = []
    for _ in tqdm(range(m)):
        new_x = random.randint(min_coord, max_coord)
        new_y = random.randint(min_coord, max_coord)

        # check for each previous house whether the new house is within 2d distance of it
        # only add the new house if none of the previous houses are close enough
        while True:
            is_valid = True
            for i in range(len(x_values_houses)):
                if in_range(new_x, new_y, x_values_houses[i], y_values_houses[i], 2 * d):
                    is_valid = False

            if is_valid:
                break
            else:
                new_x = random.randint(min_coord, max_coord)
                new_y = random.randint(min_coord, max_coord)

        x_values_houses.append(new_x)
        y_values_houses.append(new_y)

    return x_values_particles, y_values_particles, x_values_houses, y_values_houses

# prints the list of x and y values
def print_points(x_values, y_values):
    k = len(x_values)
    for i in range(k):
        print(f"Point {i}: ({x_values[i]}, {y_values[i]})")

# returns whether the specified point is within d distance of the specified house
# uses l_inf distance, so distance is defined as max(|x_p - x_h|, |y_p - y_h|)
def in_range(x_p, y_p, x_h, y_h, d):
    return max(abs(x_p - x_h), abs(y_p - y_h)) <= d

# brute force algorithm to count the number of particles inside the danger zone of each house
def brute_force(x_p, y_p, x_h, y_h, d):
    n = len(x_p)
    m = len(x_h)

    point_counts = []

    # for each house
    for i in range(m):
        point_count_i = 0
        # for each particle
        for j in range(n):
            # increase counter if the particle is within range of the house
            if in_range(x_p[j], y_p[j], x_h[i], y_h[i], d):
                point_count_i += 1
        point_counts.append(point_count_i)

    return point_counts

def print_point_counts(point_counts):
    m = len(point_counts)
    for i in range(m):
        print(f"House {i}: {point_counts[i]} points")

class PointType(IntEnum):
    SQUARETOP = 1
    POINT = 2
    SQUAREBOT = 3

@dataclass(order=True)
class Point:
    y: int
    type: PointType
    x: int
    index: int

# plane sweep algorithm to count the number of particles inside the danger zone of each house
def plane_sweep(x_p, y_p, x_h, y_h, d):
    n = len(x_p)
    m = len(x_h)
    # create return list
    point_counts = [0 for _ in range(m)]

    # create min-priority queue with square tops, points, and square bottoms
    queue = []

    # add all particle points
    for i in range(n):
        point = Point(y_p[i], PointType.POINT, x_p[i], i)
        queue.append(point)
    
    # add all squares, storing left side of the square as x coordinate
    for i in range(m):
        square_top = Point(y_h[i] - d, PointType.SQUARETOP, x_h[i] - d, i)
        queue.append(square_top)
        square_bot = Point(y_h[i] + d, PointType.SQUAREBOT, x_h[i] - d, i)
        queue.append(square_bot)

    heapq.heapify(queue)

    # create red black tree
    tree = RBTree()

    # main loop
    while len(queue) > 0:
        point: Point = heapq.heappop(queue)

        # if square top then add it to the tree
        if point.type == PointType.SQUARETOP:
            tree.insert(point.x, point)

        # if squre bottom then remove it from the tree
        elif point.type == PointType.SQUAREBOT:
            tree.remove(point.x)

        # if particle point then compare with squares in tree
        elif point.type == PointType.POINT:
            # get the square the point could be inside
            try:
                _, square = tree.floor_item(point.x)
                # check if point is within the range [square.x, square.x + 2d]
                # in which case it's inside the house's danger zone, so increment its counter
                if (point.x >= square.x) and (point.x <= (square.x + (2 * d))):
                    point_counts[square.index] += 1
                
            except KeyError:
                # no square to the left of it, so skip point
                continue
                
    return point_counts

def check_validity(point_counts_correct, point_counts_test):
    for i in range(len(point_counts_correct)):
        if point_counts_correct[i] != point_counts_test[i]:
            return False

    return True

def main():
    d = 10
    x_p, y_p, x_h, y_h = generate_instance(10**4, 10**4, 0, 10**8, d, 0)
    # print("Particles:")
    # print_points(x_p, y_p)
    # print("Houses:")
    # print_points(x_h, y_h)

    # Brute force
    start = time.perf_counter()
    point_counts_brute_force = brute_force(x_p, y_p, x_h, y_h, d)
    runtime_brute_force = time.perf_counter() - start
    print("Particles per house:")
    print_point_counts(point_counts_brute_force)

    # Plane sweep
    start = time.perf_counter()
    point_counts_plane_sweep = plane_sweep(x_p, y_p, x_h, y_h, d)
    runtime_plane_sweep = time.perf_counter() - start
    print("Particles per house:")
    print_point_counts(point_counts_plane_sweep)

    print(f"Brute force runtime: {runtime_brute_force * 1000:.6f} ms")
    print(f"Plane sweep runtime: {runtime_plane_sweep * 1000:.6f} ms")

    # check validity by comparing with brute force
    if check_validity(point_counts_brute_force, point_counts_plane_sweep):
        print("Plane sweep output is correct")
    else:
        print("Plane sweep output is wrong")

if __name__ == "__main__":
    main()