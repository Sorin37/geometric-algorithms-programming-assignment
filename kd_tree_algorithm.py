from scipy.spatial import KDTree
import numpy as np

def kd_tree_algorithm(x_house, y_house, x_particle, y_particle, d):
    kd_tree = KDTree(np.column_stack((x_particle, y_particle)))

    house_dict = {}

    for x, y in zip(x_house, y_house):
        house_dict[(x, y)] = 0

        # float('inf') is the distance metric we need because it uses Minkowski distance
        particles = kd_tree.query_ball_point(np.array([x, y]), r=d, p=float('inf'))

        house_dict[(x, y)] += len(particles)

    return house_dict