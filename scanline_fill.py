from point import set_color
from bresenham_line import draw_bresenham_line

def scanline_fill(vertices, color):
    """
    Mewarnai poligon menggunakan algoritma scanline fill.
    'vertices' adalah list of tuples.
    'color' adalah tuple (r, g, b).
    """
    set_color(color[0], color[1], color[2])

    ymin = min(v[1] for v in vertices)
    ymax = max(v[1] for v in vertices)

    for y in range(ymin, ymax + 1):
        intersections = []
        num_vertices = len(vertices)

        for i in range(num_vertices):
            p1 = vertices[i]
            p2 = vertices[(i + 1) % num_vertices]

            if p1[1] != p2[1] and min(p1[1], p2[1]) <= y < max(p1[1], p2[1]):
                x_intersect = p1[0] + (y - p1[1]) * (p2[0] - p1[0]) / (p2[1] - p1[1])
                intersections.append(int(x_intersect))

        intersections.sort()

        for i in range(0, len(intersections), 2):
            if i + 1 < len(intersections):
                x_start = intersections[i]
                x_end = intersections[i+1]
                draw_bresenham_line(x_start, y, x_end, y)