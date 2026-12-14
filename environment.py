from OpenGL.GL import *
from primitives import draw_cube, draw_cylinder, draw_sphere

def draw_sun():
    """Menggambar matahari 3D dengan efek halo cahaya di langit."""
    glPushMatrix()
    glTranslatef(-18.0, 7.6, -62.0)

    glDisable(GL_LIGHTING)

    # Inti matahari kuning keemasan
    glColor3f(1.0, 0.88, 0.15)
    draw_sphere(radius=2.1, slices=16, stacks=12)

    # Halo cahaya transparan di sekeliling matahari
    glDepthMask(GL_FALSE)
    glColor4f(1.0, 0.78, 0.10, 0.28)
    draw_sphere(radius=2.75, slices=16, stacks=12)
    glDepthMask(GL_TRUE)

    glColor4f(1.0, 1.0, 1.0, 1.0)
    glEnable(GL_LIGHTING)
    glPopMatrix()

def draw_single_cloud(scale=1.0):
    """Menggambar 1 gugus awan 3D dari gabungan beberapa bola elipsoid."""
    glPushMatrix()
    glScalef(scale, scale, scale)

    # Bagian bawah awan sedikit kebiruan/abu lembut untuk kesan volume
    glColor3f(0.90, 0.93, 0.98)
    for ox, oy, oz, sx, sy, sz in [
        (-1.4, -0.25, 0.0, 1.5, 0.65, 1.1),
        ( 0.0, -0.25, 0.1, 1.8, 0.70, 1.2),
        ( 1.5, -0.25, 0.0, 1.4, 0.60, 1.0),
    ]:
        glPushMatrix()
        glTranslatef(ox, oy, oz)
        glScalef(sx, sy, sz)
        draw_sphere(radius=1.0, slices=10, stacks=8)
        glPopMatrix()

    # Puncak awan putih cerah
    glColor3f(0.99, 0.99, 1.0)
    for ox, oy, oz, sx, sy, sz in [
        (-0.8, 0.35, 0.0, 1.2, 0.85, 0.95),
        ( 0.5, 0.48, 0.0, 1.4, 0.95, 1.05),
    ]:
        glPushMatrix()
        glTranslatef(ox, oy, oz)
        glScalef(sx, sy, sz)
        draw_sphere(radius=1.0, slices=10, stacks=8)
        glPopMatrix()

    glPopMatrix()

def draw_clouds(road_offset=0.0):
    """Menggambar deretan awan yang bergerak pelan (efek parallax)."""
    glDisable(GL_LIGHTING)

    cloud_span = 120.0
    cloud_shift = (road_offset * 0.15) % cloud_span

    cloud_configs = [
        (-36.0, 7.2, -56.0, 1.05),
        ( -4.0, 8.2, -60.0, 1.25),
        ( 24.0, 6.8, -54.0, 0.95),
        ( 52.0, 7.8, -58.0, 1.15),
        (-20.0, 7.5,  56.0, 1.10),
        ( 30.0, 8.0,  58.0, 1.20),
    ]

    for base_x, cy, cz, cscale in cloud_configs:
        cx = ((base_x - cloud_shift + 60.0) % cloud_span) - 60.0
        glPushMatrix()
        glTranslatef(cx, cy, cz)
        draw_single_cloud(scale=cscale)
        glPopMatrix()

    glEnable(GL_LIGHTING)

def draw_street_lamp(side):
    """Menggambar 1 unit lampu jalan (side = -1 untuk kiri, +1 untuk kanan)."""
    # Pondasi beton bawah tiang
    glPushMatrix()
    glColor3f(0.26, 0.28, 0.31)
    glTranslatef(0.0, 0.18, 0.0)
    glScalef(0.28, 0.36, 0.28)
    draw_cube()
    glPopMatrix()

    # Tiang besi vertikal utama (tinggi 4.3 unit)
    glPushMatrix()
    glColor3f(0.38, 0.40, 0.44)
    glTranslatef(0.0, 2.15, 0.0)
    glRotatef(90.0, 1.0, 0.0, 0.0)
    draw_cylinder(radius=0.065, length=4.3, slices=8)
    glPopMatrix()

    # Lengan lampu menjorok ke arah badan jalan (-side)
    arm_dir = -side
    glPushMatrix()
    glColor3f(0.38, 0.40, 0.44)
    glTranslatef(0.0, 4.28, arm_dir * 0.62)
    glRotatef(side * 10.0, 1.0, 0.0, 0.0)
    draw_cylinder(radius=0.045, length=1.30, slices=8)
    glPopMatrix()

    # Rumah / kap lampu di ujung lengan
    glPushMatrix()
    glColor3f(0.16, 0.18, 0.21)
    glTranslatef(0.0, 4.38, arm_dir * 1.22)
    glScalef(0.24, 0.09, 0.46)
    draw_cube()
    glPopMatrix()

    # Panel LED lampu menyala (kuning hangat terang)
    glDisable(GL_LIGHTING)
    glPushMatrix()
    glColor3f(1.0, 0.95, 0.65)
    glTranslatef(0.0, 4.32, arm_dir * 1.22)
    glScalef(0.18, 0.03, 0.38)
    draw_cube()
    glPopMatrix()
    glEnable(GL_LIGHTING)

def draw_bus_stop():
    """Menggambar halte bus DAMRI lengkap (peron, tiang, atap, bangku, rambu, kaca)."""
    # 1. Peron / lantai beton halte
    glPushMatrix()
    glColor3f(0.68, 0.70, 0.73)
    glTranslatef(0.0, 0.06, 0.0)
    glScalef(3.20, 0.14, 1.45)
    draw_cube()
    glPopMatrix()

    # 2. Empat tiang penyangga kanopi
    glColor3f(0.18, 0.28, 0.48)
    for px in [-1.42, 1.42]:
        for pz in [-0.55, 0.55]:
            glPushMatrix()
            glTranslatef(px, 1.35, pz)
            glRotatef(90.0, 1.0, 0.0, 0.0)
            draw_cylinder(radius=0.055, length=2.55, slices=8)
            glPopMatrix()

    # 3. Atap kanopi biru DAMRI + lis aksen kuning
    glPushMatrix()
    glColor3f(0.05, 0.28, 0.72)
    glTranslatef(0.0, 2.66, 0.0)
    glRotatef(-5.0, 1.0, 0.0, 0.0)
    glScalef(3.45, 0.12, 1.75)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glColor3f(0.98, 0.78, 0.10)
    glTranslatef(0.0, 2.58, -0.86)
    glScalef(3.46, 0.06, 0.04)
    draw_cube()
    glPopMatrix()

    # 4. Bangku tunggu penumpang
    glPushMatrix()
    glColor3f(0.85, 0.48, 0.15)
    glTranslatef(0.0, 0.52, 0.22)
    glScalef(2.20, 0.08, 0.44)
    draw_cube()
    glPopMatrix()

    glColor3f(0.22, 0.24, 0.28)
    for bx in [-0.85, 0.0, 0.85]:
        glPushMatrix()
        glTranslatef(bx, 0.30, 0.22)
        glScalef(0.08, 0.38, 0.36)
        draw_cube()
        glPopMatrix()

    # 5. Tiang & papan rambu "BUS STOP"
    glPushMatrix()
    glColor3f(0.35, 0.37, 0.40)
    glTranslatef(1.85, 1.35, -0.45)
    glRotatef(90.0, 1.0, 0.0, 0.0)
    draw_cylinder(radius=0.045, length=2.70, slices=8)
    glPopMatrix()

    glPushMatrix()
    glColor3f(0.05, 0.32, 0.78)
    glTranslatef(1.85, 2.45, -0.45)
    glScalef(0.06, 0.52, 0.45)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glColor3f(0.96, 0.96, 0.98)
    glTranslatef(1.85, 2.45, -0.45)
    glScalef(0.075, 0.32, 0.30)
    draw_cube()
    glPopMatrix()

    # 6. Dinding kaca transparan halte
    glDepthMask(GL_FALSE)
    glColor4f(0.60, 0.85, 0.95, 0.42)

    glPushMatrix()
    glTranslatef(0.0, 1.35, 0.55)
    glScalef(2.76, 2.15, 0.03)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glTranslatef(-1.42, 1.35, 0.0)
    glScalef(0.03, 2.15, 1.02)
    draw_cube()
    glPopMatrix()

    glDepthMask(GL_TRUE)
    glColor4f(1.0, 1.0, 1.0, 1.0)

def draw_environment(road_offset=0.0):
    road_length = 100.0
    road_width = 7.0

    # 1. ASPAL JALAN (permukaan atas tepat di Y = 0.0)
    glPushMatrix()
    glColor3f(0.20, 0.20, 0.22)
    glTranslatef(0.0, -0.05, 0.0)
    glScalef(road_length, 0.1, road_width)
    draw_cube()
    glPopMatrix()

    # 2. GARIS TEPI PUTIH
    for z_edge in [-3.15, 3.15]:
        glPushMatrix()
        glColor3f(0.92, 0.92, 0.92)
        glTranslatef(0.0, 0.015, z_edge)
        glScalef(road_length, 0.01, 0.12)
        draw_cube()
        glPopMatrix()

    # 3. MARKA PUTIH PUTUS-PUTUS BERGERAK
    spacing = 5.0
    gerak = road_offset % spacing
    for i in range(-10, 11):
        pos_x = (i * spacing) - gerak
        if -48.5 <= pos_x <= 48.5:
            glPushMatrix()
            glColor3f(0.95, 0.95, 0.95)
            glTranslatef(pos_x, 0.015, 0.0)
            glScalef(2.2, 0.01, 0.18)
            draw_cube()
            glPopMatrix()

    # 4. PEMBATAS PINGGIR JALAN / TROTOAR TIPIS
    for z_curb in [-3.7, 3.7]:
        glPushMatrix()
        glColor3f(0.55, 0.55, 0.58)
        glTranslatef(0.0, 0.05, z_curb)
        glScalef(road_length, 0.12, 0.4)
        draw_cube()
        glPopMatrix()

    # 5. TANAH / RUMPUT HIJAU DI LUAR WILAYAH JALAN
    grass_width = 30.0
    for z_grass in [-(3.9 + grass_width / 2.0), (3.9 + grass_width / 2.0)]:
        glPushMatrix()
        glColor3f(0.18, 0.48, 0.18)
        glTranslatef(0.0, -0.06, z_grass)
        glScalef(road_length, 0.1, grass_width)
        draw_cube()
        glPopMatrix()

    # 6. MATAHARI & AWAN DI LANGIT
    draw_sun()
    draw_clouds(road_offset)

    # 7. DERETAN LAMPU JALAN DI KEDUA SISI TROTOAR
    lamp_spacing = 16.0
    lamp_gerak = road_offset % lamp_spacing
    for i in range(-3, 4):
        lx = (i * lamp_spacing) - lamp_gerak
        if -47.0 <= lx <= 47.0:
            for side in [-1.0, 1.0]:
                glPushMatrix()
                glTranslatef(lx, 0.0, side * 3.85)
                draw_street_lamp(side)
                glPopMatrix()

    # 8. HALTE BUS DI SISI KANAN JALAN (+Z)
    halte_spacing = 48.0
    halte_gerak = road_offset % halte_spacing
    for i in [0, 1]:
        hx = 2.45 + (i * halte_spacing) - halte_gerak
        if -46.0 <= hx <= 46.0:
            glPushMatrix()
            glTranslatef(hx, 0.0, 4.75)
            draw_bus_stop()
            glPopMatrix()

    # 9. DERETAN POHON BERGERAK DI PINGGIR RUMPUT
    tree_spacing = 12.0
    tree_gerak = road_offset % tree_spacing
    for i in range(-4, 5):
        tx = (i * tree_spacing) - tree_gerak
        if -46.0 <= tx <= 46.0:
            for tz in [-6.2, 6.5]:
                # Lewati posisi pohon jika terlalu dekat dengan halte bus di sisi kanan (+Z)
                if tz > 0 and any(abs(tx - (2.45 + k * halte_spacing - halte_gerak)) < 3.0 for k in [0, 1]):
                    continue

                # Batang pohon
                glPushMatrix()
                glColor3f(0.42, 0.26, 0.14)
                glTranslatef(tx, 0.9, tz)
                glRotatef(90.0, 1.0, 0.0, 0.0)
                draw_cylinder(radius=0.18, length=1.8, slices=10)
                glPopMatrix()

                # Daun pohon (2 tingkat kubus hijau)
                glPushMatrix()
                glColor3f(0.10, 0.36, 0.12)
                glTranslatef(tx, 2.2, tz)
                glScalef(1.4, 1.1, 1.4)
                draw_cube()
                glPopMatrix()

                glPushMatrix()
                glColor3f(0.14, 0.44, 0.16)
                glTranslatef(tx, 2.95, tz)
                glScalef(0.95, 0.8, 0.95)
                draw_cube()
                glPopMatrix()