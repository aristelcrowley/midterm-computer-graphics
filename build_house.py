import sys
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

from point import set_color
from bresenham_line import draw_bresenham_line
from polygon import draw_polygon
from scanline_fill import scanline_fill
from midpoint_circle import draw_circle, fill_circle
from midpoint_ellipse import draw_ellipse, fill_ellipse
from fence import draw_fence

# ukuran window 800x600 pixel
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

def init():
    """ 
    Inisialisasi OpenGL.
    """
    glClearColor(0.8, 0.9, 1.0, 1.0)  
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, WINDOW_WIDTH, 0, WINDOW_HEIGHT)

def draw_scene():
    """
    Fungsi utama untuk menggambar semua komponen rumah.
    """
    # define warna (R,G,B)
    BROWN = (0.6, 0.4, 0.2)
    CREAM = (0.96, 0.96, 0.86)
    LIGHT_BLUE = (0.5, 0.8, 1.0)
    YELLOW = (1.0, 1.0, 0.0)
    DARK_GRAY = (0.3, 0.3, 0.3)
    WHITE = (1.0, 1.0, 1.0)
    GRAY_OUTLINE = (0.9, 0.9, 0.9)
    GREEN = (0.1, 0.7, 0.2)
    ORANGE_OUTLINE = (1.0, 0.6, 0.0)
    SILVER = (0.75, 0.75, 0.75)
    TREE_TRUNK = (0.5, 0.25, 0.0)
    TREE_LEAVES = (0.0, 0.5, 0.0)
    WOOD_BROWN = (0.8, 0.7, 0.6)
    DARK_BROWN = (0.45, 0.25, 0.1)

    # matahari (circle)
    sun_center = (650, 515)
    sun_radius = 50
    set_color(YELLOW[0], YELLOW[1], YELLOW[2])
    fill_circle(sun_center[0], sun_center[1], sun_radius)
    set_color(ORANGE_OUTLINE[0], ORANGE_OUTLINE[1], ORANGE_OUTLINE[2])
    draw_circle(sun_center[0], sun_center[1], sun_radius)

    # awan kiri (3 ellipse)
    set_color(WHITE[0], WHITE[1], WHITE[2])
    fill_ellipse(150, 520, 60, 30)
    fill_ellipse(200, 530, 70, 35)
    fill_ellipse(250, 510, 60, 30)
    set_color(GRAY_OUTLINE[0], GRAY_OUTLINE[1], GRAY_OUTLINE[2])
    draw_ellipse(150, 520, 60, 30)
    draw_ellipse(200, 530, 70, 35)
    draw_ellipse(250, 510, 60, 30)
    
    # awan kanan (3 ellipse)
    set_color(WHITE[0], WHITE[1], WHITE[2])
    fill_ellipse(500, 530, 50, 25)
    fill_ellipse(550, 540, 60, 30)
    fill_ellipse(600, 520, 50, 25)
    set_color(GRAY_OUTLINE[0], GRAY_OUTLINE[1], GRAY_OUTLINE[2])
    draw_ellipse(500, 530, 50, 25)
    draw_ellipse(550, 540, 60, 30)
    draw_ellipse(600, 520, 50, 25)

    # rumput (rectangle)
    grass_vertices = [(0, 0), (800, 0), (800, 100), (0, 100)]
    scanline_fill(grass_vertices, GREEN)

    # batang pohon (rectangle)
    trunk_vertices = [(100, 100), (120, 100), (120, 220), (100, 220)]
    scanline_fill(trunk_vertices, TREE_TRUNK)
    set_color(0,0,0) 
    draw_polygon(trunk_vertices)
    
    # daun(3 circle)
    set_color(TREE_LEAVES[0], TREE_LEAVES[1], TREE_LEAVES[2])
    fill_circle(110, 280, 60)
    fill_circle(150, 250, 40)
    fill_circle(70, 250, 40)
    set_color(0,0,0)
    draw_circle(110, 280, 60)
    draw_circle(150, 250, 40)
    draw_circle(70, 250, 40)

    # badan rumah (rectangle)
    house_vertices = [(250, 100), (550, 100), (550, 300), (250, 300)]
    scanline_fill(house_vertices, CREAM)
    set_color(0, 0, 0) 
    draw_polygon(house_vertices)

    # atap rumah (triangle)
    roof_vertices = [(225, 300), (575, 300), (400, 450)]
    scanline_fill(roof_vertices, BROWN)
    set_color(0, 0, 0)
    draw_polygon(roof_vertices)

    # pintu (rectangle)
    door_vertices = [(375, 100), (425, 100), (425, 220), (375, 220)]
    scanline_fill(door_vertices, DARK_GRAY)
    set_color(0, 0, 0)
    draw_polygon(door_vertices)

    # gagang pintu (circle)
    doorknob_center = (415, 160)
    doorknob_radius = 5
    set_color(DARK_BROWN[0], DARK_BROWN[1], DARK_BROWN[2])
    fill_circle(doorknob_center[0], doorknob_center[1], doorknob_radius)
    set_color(DARK_GRAY[0], DARK_GRAY[1], DARK_GRAY[2])
    draw_circle(doorknob_center[0], doorknob_center[1], doorknob_radius)

    # jendela kiri (rectangle dengan garis vertikal dan horizontal)
    window_left_vertices = [(280, 180), (340, 180), (340, 240), (280, 240)]
    scanline_fill(window_left_vertices, LIGHT_BLUE)
    set_color(0, 0, 0)
    draw_polygon(window_left_vertices)
    draw_bresenham_line(310, 180, 310, 240)
    draw_bresenham_line(280, 210, 340, 210)

    # jendela kanan (rectangle dengan garis vertikal dan horizontal)
    window_right_vertices = [(460, 180), (520, 180), (520, 240), (460, 240)]
    scanline_fill(window_right_vertices, LIGHT_BLUE)
    set_color(0, 0, 0)
    draw_polygon(window_right_vertices)
    draw_bresenham_line(490, 180, 490, 240)
    draw_bresenham_line(460, 210, 520, 210)
    
    # gambar pagar (rectangle dan garis horizontal berulang)
    draw_fence(WOOD_BROWN, DARK_BROWN, SILVER)

def display():
    """
    Fungsi display GLUT.
    """
    glClear(GL_COLOR_BUFFER_BIT)
    draw_scene()
    glFlush()

def main():
    """
    Fungsi utama untuk menjalankan program.
    """
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Gambar Rumah Sederhana")
    glutDisplayFunc(display)
    init()
    glutMainLoop()

if __name__ == "__main__":
    main()