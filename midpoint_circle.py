from point import draw_point
from bresenham_line import draw_bresenham_line

def _draw_circle_points(xc, yc, x, y):
    """
    Fungsi tambahan untuk menggambar 8 point symmetric dari circle.
    """
    draw_point(xc + x, yc + y)
    draw_point(xc - x, yc + y)
    draw_point(xc + x, yc - y)
    draw_point(xc - x, yc - y)
    draw_point(xc + y, yc + x)
    draw_point(xc - y, yc + x)
    draw_point(xc + y, yc - x)
    draw_point(xc - y, yc - x)

def draw_circle(xc, yc, r):
    """
    Menggambar lingkaran dengan center (xc, yc) and nilai radius (r) menggunakan midpoint circle algorithm (untuk tepi lingkaran).
    """
    x = 0
    y = r
    p = 1 - r

    _draw_circle_points(xc, yc, x, y)

    while x < y:
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
        
        _draw_circle_points(xc, yc, x, y)

def fill_circle(xc, yc, r):
    """
    Isi lingkaran dengan menggambarkan garis-garis horizontal (untuk bagian dalam lingkaran).
    """
    x = 0
    y = r
    p = 1 - r

    while x < y:
        draw_bresenham_line(xc - x, yc + y, xc + x, yc + y)
        draw_bresenham_line(xc - x, yc - y, xc + x, yc - y)
        draw_bresenham_line(xc - y, yc + x, xc + y, yc + x)
        draw_bresenham_line(xc - y, yc - x, xc + y, yc - x)
        
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1