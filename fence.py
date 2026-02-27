from polygon import draw_polygon
from scanline_fill import scanline_fill
from bresenham_line import draw_bresenham_line
from point import set_color

def draw_fence(WOOD_BROWN, DARK_BROWN, SILVER):
    """
    Fungsi tambahan untuk menggambar pagar agar di main func tidak "rame" dan "berisik".
    """
    pagar_x_kiri = 0  
    pagar_x_kanan = 800 
    tali_y_atas = 125
    tali_y_bawah = 95
    lebar_tiang = 10 
    
    set_color(SILVER[0], SILVER[1], SILVER[2])
    draw_bresenham_line(pagar_x_kiri, tali_y_atas, pagar_x_kanan, tali_y_atas)
    draw_bresenham_line(pagar_x_kiri, tali_y_bawah, pagar_x_kanan, tali_y_bawah)

    for x in range(pagar_x_kiri, pagar_x_kanan, 30): 
        tiang_y_bawah = 80
        tiang_y_atas = 140 
        
        tiang_vertices = [
            (x, tiang_y_bawah),
            (x + lebar_tiang, tiang_y_bawah),
            (x + lebar_tiang, tiang_y_atas),
            (x, tiang_y_atas)
        ]

        scanline_fill(tiang_vertices, WOOD_BROWN)
        set_color(DARK_BROWN[0], DARK_BROWN[1], DARK_BROWN[2])
        draw_polygon(tiang_vertices)