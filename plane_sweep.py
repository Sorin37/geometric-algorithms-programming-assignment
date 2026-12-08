import math
from avl_tree import insert, delete, inOrderTraversal, getPredecessorSuccessor

def plane_sweep(H, P, d, increment = 1):
    """
    :param H: n (x, y) tuple of coordinates of the houses
    :param P: m (x, y) tuple of coordinates of the particles
    :param d: the unsafe distance from the house
    :return: The particles that affect each house
    Complexity: O((n+m)log(n+m))
    """

    # determine the range of the sweep based on the coordinates of the region of the houses
    min_y = math.inf
    max_y = -math.inf

    for x, y in H:
        if y - d < min_y:
            min_y = y - d
        if y + d > max_y:
            max_y = y + d

    # create a new set of coordinates that depict the beginning and the end of the region of the house
    status_vertices = []

    for x, y in H:
        status_vertices.append((x, y + d, 'start'))
        status_vertices.append((x, y - d, 'end'))

    # add the particles as well
    for x, y in P:
        status_vertices.append((x, y, 'particle'))

    # get the vertices in order of the sweep
    ordered_vertices_by_sweep = []
    for sweep in reversed(range(min_y, max_y + 1, increment)):
        encountered_vertices = [x for x in status_vertices if x[1] == sweep]

        # order encountered_vertices in the order start > particle > end
        ordered_vertices_on_sweep = []
        for x, y, status in encountered_vertices:
            if status == 'start':
                ordered_vertices_on_sweep.append((x, y, 'start'))

        for x, y, status in encountered_vertices:
            if status == 'particle':
                ordered_vertices_on_sweep.append((x, y, 'particle'))

        for x, y, status in encountered_vertices:
            if status == 'end':
                ordered_vertices_on_sweep.append((x, y, 'end'))

        ordered_vertices_by_sweep.extend(ordered_vertices_on_sweep)

    # treat the cases
    house_dict = {}
    root = None

    for x, y, status in ordered_vertices_by_sweep:
        if status == 'start':
            house_dict[(x, y - d)] = 0

            root = insert(root, (x, y - d))

        if status == 'particle':
            root = insert(root, (x, y))

            left, right = getPredecessorSuccessor(root, (x, y))

            if left is not None:
                if left[0] + d >= x:
                    house_dict[left] += 1

            if right is not None:
                if right[0] - d <= x:
                    house_dict[right] += 1

            root = delete(root, (x, y))


        if status == 'end':
            root = delete(root, (x, y + d))

    return house_dict

def infinity_norm_distance(x1, y1, x2, y2):
    return max([abs(x1-x2), abs(y1-y2)])