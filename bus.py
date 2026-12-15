import random
from OpenGL.GL import *
from primitives import draw_cube, draw_cylinder, draw_sphere, draw_textured_quad

# Titik ujung pipa knalpot (koordinat lokal bis) sebagai lokasi keluarnya asap
EXHAUST_TIP = (-3.24, 0.40, -0.70)
SMOKE_MAX = 80

def draw_chassis():
    # Rangka bawah / kolong bis
    glPushMatrix()
    glColor3f(0.14, 0.14, 0.16)
    glTranslatef(0.0, 0.46, 0.0)
    glScalef(5.8, 0.14, 1.95)
    draw_cube()
    glPopMatrix()

    # Rangka bawah / kolong bis
    glPushMatrix()
    glColor3f(0.14, 0.14, 0.16)
    glTranslatef(0.0, 0.46, 0.0)
    glScalef(5.8, 0.14, 1.95)
    draw_cube()
    glPopMatrix()

def draw_exhaust():
    # Peredam suara (muffler) di bawah rangka, bagian belakang kiri
    glPushMatrix()
    glColor3f(0.30, 0.31, 0.34)
    glTranslatef(-2.45, 0.40, -0.70)
    glRotatef(90.0, 0.0, 1.0, 0.0)
    draw_cylinder(radius=0.12, length=0.60, slices=20)
    glPopMatrix()

    # Pipa knalpot memanjang ke belakang (menembus bawah bumper belakang)
    glPushMatrix()
    glColor3f(0.45, 0.45, 0.48)
    glTranslatef(-2.85, 0.40, -0.70)
    glRotatef(90.0, 0.0, 1.0, 0.0)
    draw_cylinder(radius=0.06, length=0.75, slices=16)
    glPopMatrix()

    # Cincin ujung pipa (silver) dan lubang keluaran gelap
    glPushMatrix()
    glColor3f(0.80, 0.81, 0.85)
    glTranslatef(-3.20, 0.40, -0.70)
    glRotatef(90.0, 0.0, 1.0, 0.0)
    draw_cylinder(radius=0.075, length=0.05, slices=16)
    glPopMatrix()

    glPushMatrix()
    glColor3f(0.04, 0.04, 0.05)
    glTranslatef(-3.226, 0.40, -0.70)
    glRotatef(90.0, 0.0, 1.0, 0.0)
    draw_cylinder(radius=0.045, length=0.01, slices=16)
    glPopMatrix()

    # Penggantung pipa ke rangka
    glPushMatrix()
    glColor3f(0.14, 0.14, 0.16)
    glTranslatef(-2.65, 0.45, -0.70)
    glScalef(0.06, 0.14, 0.14)
    draw_cube()
    glPopMatrix()

def update_exhaust_smoke(particles, drive_dir=0, engine_on=True):
    """Memperbarui sistem partikel asap: emisi baru, gerak naik, dan umur partikel."""
    # Emisi: lebih padat saat bis melaju (mesin digas), jarang saat idle
    if engine_on and len(particles) < SMOKE_MAX:
        rate = 0.55 if drive_dir != 0 else 0.20
        if random.random() < rate:
            particles.append({
                "pos": list(EXHAUST_TIP),
                "vel": [random.uniform(-0.034, -0.026),
                        random.uniform(0.006, 0.010),
                        random.uniform(-0.004, 0.004)],
                "age": 0,
                "life": random.randint(60, 90),
            })

    # Asap terseret udara di belakang bis (0.6 x kecepatan jalan)
    drift = -0.15 * 0.6 * drive_dir

    for p in particles:
        p["vel"][0] *= 0.96                              # hambatan udara
        p["vel"][1] += 0.00020                           # daya apung asap panas
        p["vel"][2] += random.uniform(-0.0004, 0.0004)   # turbulensi samping
        p["pos"][0] += p["vel"][0] + drift
        p["pos"][1] += p["vel"][1]
        p["pos"][2] += p["vel"][2]
        p["age"] += 1

    particles[:] = [p for p in particles if p["age"] < p["life"]]

def draw_exhaust_smoke(particles):
    """Menggambar asap knalpot sebagai bola transparan yang membesar dan memudar."""
    if not particles:
        return

    glDisable(GL_LIGHTING)
    glDepthMask(GL_FALSE)   # asap tidak menulis depth agar tidak saling menutup

    for p in particles:
        t = p["age"] / p["life"]            # 0.0 (baru keluar) -> 1.0 (hilang)
        radius = 0.07 + 0.40 * t            # asap memuai membesar
        gray = 0.20 + 0.52 * t              # abu gelap -> abu muda
        alpha = 0.60 * (1.0 - t)            # memudar menuju transparan

        glColor4f(gray, gray, gray + 0.02, alpha)
        glPushMatrix()
        glTranslatef(p["pos"][0], p["pos"][1], p["pos"][2])
        draw_sphere(radius=radius, slices=10, stacks=8)
        glPopMatrix()

    glDepthMask(GL_TRUE)
    glColor4f(1.0, 1.0, 1.0, 1.0)
    glEnable(GL_LIGHTING)

def draw_body_and_livery():
    # Badan utama bis DAMRI (biru) -> X:[-3..3], Y:[0.52..2.44], Z:[-1.1..1.1]
    glPushMatrix()
    glColor3f(0.05, 0.28, 0.72)
    glTranslatef(0.0, 1.48, 0.0)
    glScalef(6.0, 1.92, 2.2)
    draw_cube()
    glPopMatrix()

    # Lapisan atap putih tipis
    glPushMatrix()
    glColor3f(0.92, 0.94, 0.98)
    glTranslatef(0.0, 2.46, 0.0)
    glScalef(5.85, 0.06, 2.08)
    draw_cube()
    glPopMatrix()

    # Strip livery sisi kiri (-Z, penuh sepanjang bodi)
    glPushMatrix()
    glColor3f(0.96, 0.96, 0.98)  # Strip putih
    glTranslatef(0.0, 1.29, -1.112)
    glScalef(5.98, 0.11, 0.02)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glColor3f(0.98, 0.78, 0.10)  # Aksen kuning
    glTranslatef(0.0, 1.18, -1.112)
    glScalef(5.98, 0.06, 0.02)
    draw_cube()
    glPopMatrix()

    # Strip livery sisi kanan (+Z, berhenti rapi sebelum pintu di X=2.05)
    glPushMatrix()
    glColor3f(0.96, 0.96, 0.98)  # Strip putih
    glTranslatef(-0.47, 1.29, 1.112)
    glScalef(5.04, 0.11, 0.02)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glColor3f(0.98, 0.78, 0.10)  # Aksen kuning
    glTranslatef(-0.47, 1.18, 1.112)
    glScalef(5.04, 0.06, 0.02)
    draw_cube()
    glPopMatrix()

    # Strip livery belakang (-X)
    glPushMatrix()
    glColor3f(0.96, 0.96, 0.98)
    glTranslatef(-3.012, 1.29, 0.0)
    glScalef(0.02, 0.11, 2.18)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glColor3f(0.98, 0.78, 0.10)
    glTranslatef(-3.012, 1.18, 0.0)
    glScalef(0.02, 0.06, 2.18)
    draw_cube()
    glPopMatrix()

def draw_windows():
    frame_color = (0.12, 0.14, 0.18)
    glass_color = (0.55, 0.82, 0.95)

    # 1. Kaca depan supir (+X)
    glPushMatrix()
    glColor3f(*frame_color)
    glTranslatef(3.012, 1.80, 0.0)
    glScalef(0.02, 0.92, 2.02)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glColor3f(*glass_color)
    glTranslatef(3.026, 1.80, 0.0)
    glScalef(0.02, 0.84, 1.94)
    draw_cube()
    glPopMatrix()

    # Papan jurusan LED di atas kaca depan
    glPushMatrix()
    glColor3f(0.08, 0.08, 0.10)
    glTranslatef(3.015, 2.33, 0.0)
    glScalef(0.03, 0.16, 1.25)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glColor3f(1.0, 0.85, 0.15)
    glTranslatef(3.035, 2.33, 0.0)
    glScalef(0.015, 0.07, 1.05)
    draw_cube()
    glPopMatrix()

    # 2. Kaca belakang (-X)
    glPushMatrix()
    glColor3f(*frame_color)
    glTranslatef(-3.012, 1.84, 0.0)
    glScalef(0.02, 0.78, 1.92)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glColor3f(*glass_color)
    glTranslatef(-3.026, 1.84, 0.0)
    glScalef(0.02, 0.70, 1.84)
    draw_cube()
    glPopMatrix()

    # 3. Kaca penumpang sisi kanan (+Z, 4 jendela di belakang pintu)
    for wx in [-2.25, -1.10, 0.05, 1.20]:
        glPushMatrix()
        glColor3f(*frame_color)
        glTranslatef(wx, 1.84, 1.112)
        glScalef(1.04, 0.78, 0.02)
        draw_cube()
        glPopMatrix()

        glPushMatrix()
        glColor3f(*glass_color)
        glTranslatef(wx, 1.84, 1.126)
        glScalef(0.96, 0.70, 0.02)
        draw_cube()
        glPopMatrix()

    # 4. Kaca penumpang & supir sisi kiri (-Z, 5 jendela penuh)
    for wx in [-2.25, -1.10, 0.05, 1.20, 2.35]:
        glPushMatrix()
        glColor3f(*frame_color)
        glTranslatef(wx, 1.84, -1.112)
        glScalef(1.04, 0.78, 0.02)
        draw_cube()
        glPopMatrix()

        glPushMatrix()
        glColor3f(*glass_color)
        glTranslatef(wx, 1.84, -1.126)
        glScalef(0.96, 0.70, 0.02)
        draw_cube()
        glPopMatrix()

def draw_door(door_angle=0.0):
    # Area dalam pintu (gelap, terlihat saat pintu terbuka)
    glPushMatrix()
    glColor3f(0.08, 0.09, 0.12)
    glTranslatef(2.50, 1.38, 1.110)
    glScalef(0.68, 1.58, 0.015)
    draw_cube()
    glPopMatrix()

    # Daun pintu dengan pivot engsel di tepi depan (X = 2.85)
    glPushMatrix()
    glTranslatef(2.85, 1.38, 1.125)        # Pindah ke titik engsel
    glRotatef(door_angle, 0.0, 1.0, 0.0)   # Putar membuka ke arah luar (+Z)

    # Panel daun pintu (biru sedikit lebih gelap agar kontras)
    glPushMatrix()
    glColor3f(0.03, 0.21, 0.56)
    glTranslatef(-0.35, 0.0, 0.0)
    glScalef(0.70, 1.56, 0.03)
    draw_cube()
    glPopMatrix()

    # Kaca atas pintu
    glPushMatrix()
    glColor3f(0.55, 0.82, 0.95)
    glTranslatef(-0.35, 0.36, 0.02)
    glScalef(0.54, 0.70, 0.015)
    draw_cube()
    glPopMatrix()

    # Gagang pintu silver
    glPushMatrix()
    glColor3f(0.85, 0.85, 0.88)
    glTranslatef(-0.58, -0.10, 0.028)
    glScalef(0.06, 0.20, 0.025)
    draw_cube()
    glPopMatrix()

    glPopMatrix()

def draw_roof_ac():
    # Bodi utama unit AC di atap
    glPushMatrix()
    glColor3f(0.90, 0.92, 0.95)
    glTranslatef(-0.2, 2.61, 0.0)
    glScalef(2.7, 0.26, 1.40)
    draw_cube()
    glPopMatrix()

    # Dua kisi ventilasi gelap di atas unit AC
    glColor3f(0.22, 0.24, 0.28)
    for vx in [-0.75, 0.35]:
        glPushMatrix()
        glTranslatef(vx, 2.75, 0.0)
        glScalef(0.85, 0.025, 0.95)
        draw_cube()
        glPopMatrix()

def draw_bumpers_and_lights():
    # Bumper depan & belakang
    glColor3f(0.15, 0.16, 0.18)
    for bx in [3.07, -3.07]:
        glPushMatrix()
        glTranslatef(bx, 0.62, 0.0)
        glScalef(0.18, 0.26, 2.26)
        draw_cube()
        glPopMatrix()

    # Plat nomor kuning (khas angkutan umum DAMRI)
    glColor3f(0.95, 0.80, 0.10)
    for px in [3.165, -3.165]:
        glPushMatrix()
        glTranslatef(px, 0.62, 0.0)
        glScalef(0.02, 0.13, 0.44)
        draw_cube()
        glPopMatrix()

    # Grill radiator depan
    glPushMatrix()
    glColor3f(0.18, 0.19, 0.22)
    glTranslatef(3.02, 0.98, 0.0)
    glScalef(0.04, 0.30, 1.05)
    draw_cube()
    glPopMatrix()

    # Lampu utama depan (putih hangat) & sein depan (oranye)
    for side in [-1.0, 1.0]:
        glPushMatrix()
        glColor3f(1.0, 0.97, 0.78)
        glTranslatef(3.03, 0.96, side * 0.80)
        glScalef(0.05, 0.17, 0.32)
        draw_cube()
        glPopMatrix()

        glPushMatrix()
        glColor3f(1.0, 0.55, 0.0)
        glTranslatef(3.03, 0.80, side * 0.88)
        glScalef(0.05, 0.08, 0.16)
        draw_cube()
        glPopMatrix()

        # Lampu rem belakang (merah) & sein belakang (oranye)
        glPushMatrix()
        glColor3f(0.88, 0.10, 0.10)
        glTranslatef(-3.03, 0.96, side * 0.82)
        glScalef(0.05, 0.20, 0.30)
        draw_cube()
        glPopMatrix()

        glPushMatrix()
        glColor3f(1.0, 0.58, 0.0)
        glTranslatef(-3.03, 0.79, side * 0.82)
        glScalef(0.05, 0.09, 0.30)
        draw_cube()
        glPopMatrix()

def draw_mirrors():
    glColor3f(0.12, 0.12, 0.14)
    for side in [-1.0, 1.0]:
        # Tangkai spion
        glPushMatrix()
        glTranslatef(3.06, 2.02, side * 1.17)
        glScalef(0.24, 0.04, 0.18)
        draw_cube()
        glPopMatrix()

        # Rumah kaca spion
        glPushMatrix()
        glTranslatef(3.16, 1.86, side * 1.25)
        glScalef(0.08, 0.34, 0.12)
        draw_cube()
        glPopMatrix()

def draw_wheel(wheel_angle=0.0):
    glPushMatrix()
    glRotatef(wheel_angle, 0.0, 0.0, 1.0)

    # Ban karet hitam (radius 0.55 -> menyentuh aspal di Y = 0.0)
    glColor3f(0.12, 0.12, 0.14)
    draw_cylinder(radius=0.55, length=0.36, slices=32)

    # Velg silver
    glColor3f(0.76, 0.78, 0.82)
    draw_cylinder(radius=0.33, length=0.38, slices=24)

    # Palang velg menyilang agar putaran roda terlihat jelas
    glColor3f(0.25, 0.27, 0.30)
    glPushMatrix()
    glScalef(0.56, 0.08, 0.395)
    draw_cube()
    glPopMatrix()

    glPushMatrix()
    glScalef(0.08, 0.56, 0.395)
    draw_cube()
    glPopMatrix()

    # Tutup poros tengah
    glColor3f(0.35, 0.37, 0.40)
    draw_cylinder(radius=0.10, length=0.41, slices=16)

    glPopMatrix()

def draw_damri_logos(logo_tex):
    """Menempelkan tulisan putih 'DAMRI' di sisi kanan, kiri, depan, dan belakang."""
    if logo_tex is None:
        return

    # 1. Sisi kanan (+Z), tepat di ruang biru antara roda depan dan belakang
    glPushMatrix()
    glTranslatef(-0.15, 0.84, 1.125)
    draw_textured_quad(logo_tex, 1.85, 0.48)
    glPopMatrix()

    # 2. Sisi kiri (-Z), diputar 180 derajat agar teks tidak terbalik
    glPushMatrix()
    glTranslatef(-0.15, 0.84, -1.125)
    glRotatef(180.0, 0.0, 1.0, 0.0)
    draw_textured_quad(logo_tex, 1.85, 0.48)
    glPopMatrix()

    # 3. Bagian depan (+X), di antara grill dan kaca depan
    glPushMatrix()
    glTranslatef(3.025, 1.24, 0.0)
    glRotatef(90.0, 0.0, 1.0, 0.0)
    draw_textured_quad(logo_tex, 0.85, 0.18)
    glPopMatrix()

    # 4. Bagian belakang (-X), di antara lampu rem kiri dan kanan
    glPushMatrix()
    glTranslatef(-3.025, 0.96, 0.0)
    glRotatef(-90.0, 0.0, 1.0, 0.0)
    draw_textured_quad(logo_tex, 0.95, 0.22)
    glPopMatrix()

def draw_bus(wheel_angle=0.0, door_angle=0.0, logo_tex=None, suspension_y=0.0, smoke_particles=None):
    # 1. KELOMPOK BAWAH: As roda & 4 roda (tetap menapak di aspal Y = 0.0)
    glColor3f(0.22, 0.22, 0.25)
    for x_axle in [1.45, -1.75]:
        glPushMatrix()
        glTranslatef(x_axle, 0.55, 0.0)
        draw_cylinder(radius=0.08, length=2.0, slices=16)
        glPopMatrix()

    wheel_positions = [
        ( 1.45, 0.55,  1.00),  # Depan kanan
        ( 1.45, 0.55, -1.00),  # Depan kiri
        (-1.75, 0.55,  1.00),  # Belakang kanan
        (-1.75, 0.55, -1.00),  # Belakang kiri
    ]
    for wx, wy, wz in wheel_positions:
        glPushMatrix()
        glTranslatef(wx, wy, wz)
        draw_wheel(wheel_angle)
        glPopMatrix()

    # 2. KELOMPOK ATAS: Bodi & seluruh komponen atas (mengikuti ayunan suspensi)
    glPushMatrix()
    glTranslatef(0.0, suspension_y, 0.0)

    draw_chassis()
    draw_exhaust()
    draw_body_and_livery()
    draw_windows()
    draw_door(door_angle)
    draw_roof_ac()
    draw_bumpers_and_lights()
    draw_mirrors()
    draw_damri_logos(logo_tex)

    glPopMatrix()

    # 3. ASAP KNALPOT: partikel transparan digambar paling akhir (di luar ayunan suspensi)
    if smoke_particles:
        draw_exhaust_smoke(smoke_particles)
