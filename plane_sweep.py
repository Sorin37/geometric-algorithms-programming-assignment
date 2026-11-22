import math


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

    for x, y, status in ordered_vertices_by_sweep:
        print(x, y, status)

    return min_y, max_y

def infinity_norm_distance(x1, y1, x2, y2):
    return max([abs(x1-x2), abs(y1-y2)])