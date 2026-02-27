from point import draw_point
from bresenham_line import draw_bresenham_line

def _draw_ellipse_points(xc, yc, x, y):
    """
    Fungsi tambahan untuk menggambar 4 point symmetric dari ellipse.
    """
    draw_point(xc + x, yc + y)
    draw_point(xc - x, yc + y)
    draw_point(xc + x, yc - y)
    draw_point(xc - x, yc - y)

def draw_ellipse(xc, yc, rx, ry):
    """
    Menggambar lingkaran dengan center (xc, yc) and nilai radii (rx, ry)) menggunakan midpoint ellipse algorithm (untuk tepi ellipse).
    """
    x = 0
    y = ry
    rx2 = rx * rx
    ry2 = ry * ry
    p1 = ry2 - rx2 * ry + 0.25 * rx2
    
    while 2 * ry2 * x < 2 * rx2 * y:
        _draw_ellipse_points(xc, yc, x, y)
        x += 1
        if p1 < 0:
            p1 += 2 * ry2 * x + ry2
        else:
            y -= 1
            p1 += 2 * ry2 * x - 2 * rx2 * y + ry2
    
    p2 = ry2 * (x + 0.5)**2 + rx2 * (y - 1)**2 - rx2 * ry2
    
    while y >= 0:
        _draw_ellipse_points(xc, yc, x, y)
        y -= 1
        if p2 > 0:
            p2 += -2 * rx2 * y + rx2
        else:
            x += 1
            p2 += 2 * ry2 * x - 2 * rx2 * y + rx2

def fill_ellipse(xc, yc, rx, ry):
    """
    Isi ellipse dengan menggambarkan garis-garis horizontal (untuk bagian dalam ellipse).
    """
    x = 0
    y = ry
    rx2 = rx * rx
    ry2 = ry * ry
    p1 = ry2 - rx2 * ry + 0.25 * rx2
    
    while 2 * ry2 * x < 2 * rx2 * y:
        draw_bresenham_line(xc - x, yc + y, xc + x, yc + y)
        draw_bresenham_line(xc - x, yc - y, xc + x, yc - y)
        x += 1
        if p1 < 0:
            p1 += 2 * ry2 * x + ry2
        else:
            y -= 1
            p1 += 2 * ry2 * x - 2 * rx2 * y + ry2
    
    p2 = ry2 * (x + 0.5)**2 + rx2 * (y - 1)**2 - rx2 * ry2
    
    while y >= 0:
        draw_bresenham_line(xc - x, yc + y, xc + x, yc + y)
        draw_bresenham_line(xc - x, yc - y, xc + x, yc - y)
        y -= 1
        if p2 > 0:
            p2 += -2 * rx2 * y + rx2
        else:
            x += 1
            p2 += 2 * ry2 * x - 2 * rx2 * y + rx2