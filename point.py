from OpenGL.GL import *

def set_color(r, g, b):
    """
    Mengatur warna gambar saat ini menggunakan nilai RGB (0.0 - 1.0).
    """
    glColor3f(r, g, b)

def draw_point(x, y):
    """
    Menggambar satu titik/pixel pada koordinat (x, y).
    """
    glBegin(GL_POINTS)
    glVertex2i(x, y)
    glEnd()