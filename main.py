import math
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from primitives import draw_axes, create_text_texture
from environment import draw_environment
from bus import draw_bus, update_exhaust_smoke

WIDTH, HEIGHT = 1000, 700

def init_opengl():
    glClearColor(0.55, 0.78, 0.95, 1.0)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_NORMALIZE)

    # Aktifkan alpha blending untuk tekstur transparan teks "DAMRI"
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    # Pencahayaan dasar agar sisi 3D berdimensi
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)
    glLightfv(GL_LIGHT0, GL_POSITION, [10.0, 15.0, 10.0, 1.0])
    glLightfv(GL_LIGHT0, GL_AMBIENT, [0.35, 0.35, 0.35, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [0.85, 0.85, 0.85, 1.0])

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, WIDTH / HEIGHT, 0.1, 150.0)
    glMatrixMode(GL_MODELVIEW)

def main():
    pygame.init()
    pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("UAS Grafika Komputer - Bis DAMRI 3D")
    init_opengl()

    # Buat tekstur tulisan DAMRI sekali saat startup
    logo_tex = create_text_texture("DAMRI", font_size=96, color=(255, 255, 255))

    cam_angle_x = 20.0
    cam_angle_y = -35.0
    cam_zoom = -12.0

    bus_rot_x = 0.0
    bus_rot_y = 0.0

    drive_dir = 0
    wheel_angle = 0.0
    road_offset = 0.0

    door_open = False
    door_angle = 0.0
    show_axes = False

    engine_on = True
    smoke_particles = []

    print("=== KONTROL SIMULASI BIS DAMRI 3D ===")
    print("[Panah] : Putar Kamera Keliling Objek")
    print("[W/A/S/D] : Putar Objek Bis (Sumbu X & Y)")
    print("[+ / -] : Zoom In / Zoom Out")
    print("[SPACE] : Maju / Stop Bis Maju")
    print("[  B  ] : Mundur / Stop Bis Mundur")
    print("[  O  ] : Buka / Tutup Pintu Penumpang")
    print("[  E  ] : Nyalakan / Matikan Mesin (Asap Knalpot)")
    print("[  R  ] : Reset Posisi Kamera")
    print("[  G  ] : Tampilkan / Sembunyikan Sumbu XYZ")
    print("[ ESC ] : Keluar Program")

    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    drive_dir = 0 if drive_dir == 1 else 1
                elif event.key == pygame.K_b:
                    drive_dir = 0 if drive_dir == -1 else -1
                elif event.key == pygame.K_o:
                    door_open = not door_open
                elif event.key == pygame.K_e:
                    engine_on = not engine_on
                elif event.key == pygame.K_r:
                    cam_angle_x = 20.0
                    cam_angle_y = -35.0
                    cam_zoom = -12.0
                    bus_rot_x = 0.0
                    bus_rot_y = 0.0
                elif event.key == pygame.K_g:
                    show_axes = not show_axes

        # Input kamera kontinu
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            cam_angle_y -= 1.5
        if keys[pygame.K_RIGHT]:
            cam_angle_y += 1.5
        if keys[pygame.K_UP]:
            cam_angle_x = min(85.0, cam_angle_x + 1.5)
        if keys[pygame.K_DOWN]:
            cam_angle_x = max(5.0, cam_angle_x - 1.5)
        if keys[pygame.K_EQUALS] or keys[pygame.K_KP_PLUS]:
            cam_zoom = min(-5.0, cam_zoom + 0.2)
        if keys[pygame.K_MINUS] or keys[pygame.K_KP_MINUS]:
            cam_zoom = max(-30.0, cam_zoom - 0.2)
        
        # Kontrol rotasi objek bis secara independen
        if keys[pygame.K_a]:
            bus_rot_y += 1.5
        if keys[pygame.K_d]:
            bus_rot_y -= 1.5
        if keys[pygame.K_w]:
            bus_rot_x = min(30.0, bus_rot_x + 1.5)
        if keys[pygame.K_s]:
            bus_rot_x = max(-30.0, bus_rot_x - 1.5)

        # Update animasi jalan, roda, & suspensi
        if drive_dir:
            wheel_angle = (wheel_angle - 5.0 * drive_dir) % 360.0
            road_offset += 0.15 * drive_dir
            suspension_y = math.sin(road_offset * 4.5) * 0.018
        else:
            suspension_y = 0.0
        
        # Update animasi pintu secara halus (0 <-> 75 derajat)
        target_door = 75.0 if door_open else 0.0
        if door_angle < target_door:
            door_angle = min(target_door, door_angle + 3.0)
        elif door_angle > target_door:
            door_angle = max(target_door, door_angle - 3.0)

        # Update partikel asap knalpot (emisi, gerak naik, & umur partikel)
        update_exhaust_smoke(smoke_particles, drive_dir, engine_on)

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()

        # Posisi & rotasi kamera orbit
        glTranslatef(0.0, -1.0, cam_zoom)
        glRotatef(cam_angle_x, 1.0, 0.0, 0.0)
        glRotatef(cam_angle_y, 0.0, 1.0, 0.0)

        if show_axes:
            draw_axes()
        draw_environment(road_offset)
        glPushMatrix()
        glRotatef(bus_rot_y, 0.0, 1.0, 0.0)
        glRotatef(bus_rot_x, 0.0, 0.0, 1.0)
        draw_bus(wheel_angle, door_angle, logo_tex, suspension_y, smoke_particles)
        glPopMatrix()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()