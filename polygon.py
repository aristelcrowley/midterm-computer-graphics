from bresenham_line import draw_bresenham_line

def draw_polygon(vertices):
    """
    Menggambar poligon dengan menghubungkan titik-titik (vertices) secara berurutan.
    """
    num_vertices = len(vertices)
    if num_vertices < 2:
        return 
        
    for i in range(num_vertices):
        p1 = vertices[i]
        p2 = vertices[(i + 1) % num_vertices] 
        
        draw_bresenham_line(p1[0], p1[1], p2[0], p2[1])