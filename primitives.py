import math
import pygame
from OpenGL.GL import *

def draw_axes(length=3.0):
    glDisable(GL_LIGHTING)
    glLineWidth(2.0)
    glBegin(GL_LINES)
    # Sumbu X = Merah (Depan/Belakang bis)
    glColor3f(1.0, 0.0, 0.0)
    glVertex3f(0.0, 0.02, 0.0)
    glVertex3f(length, 0.02, 0.0)
    # Sumbu Y = Hijau (Atas)
    glColor3f(0.0, 1.0, 0.0)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, length, 0.0)
    # Sumbu Z = Biru (Kanan/Kiri bis)
    glColor3f(0.0, 0.3, 1.0)
    glVertex3f(0.0, 0.02, 0.0)
    glVertex3f(0.0, 0.02, length)
    glEnd()
    glEnable(GL_LIGHTING)

def draw_cube():
    glBegin(GL_QUADS)
    # Depan (+Z)
    glNormal3f(0.0, 0.0, 1.0)
    glVertex3f(-0.5, -0.5,  0.5)
    glVertex3f( 0.5, -0.5,  0.5)
    glVertex3f( 0.5,  0.5,  0.5)
    glVertex3f(-0.5,  0.5,  0.5)
    # Belakang (-Z)
    glNormal3f(0.0, 0.0, -1.0)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f(-0.5,  0.5, -0.5)
    glVertex3f( 0.5,  0.5, -0.5)
    glVertex3f( 0.5, -0.5, -0.5)
    # Kiri (-X)
    glNormal3f(-1.0, 0.0, 0.0)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f(-0.5, -0.5,  0.5)
    glVertex3f(-0.5,  0.5,  0.5)
    glVertex3f(-0.5,  0.5, -0.5)
    # Kanan (+X)
    glNormal3f(1.0, 0.0, 0.0)
    glVertex3f( 0.5, -0.5, -0.5)
    glVertex3f( 0.5,  0.5, -0.5)
    glVertex3f( 0.5,  0.5,  0.5)
    glVertex3f( 0.5, -0.5,  0.5)
    # Atas (+Y)
    glNormal3f(0.0, 1.0, 0.0)
    glVertex3f(-0.5,  0.5, -0.5)
    glVertex3f(-0.5,  0.5,  0.5)
    glVertex3f( 0.5,  0.5,  0.5)
    glVertex3f( 0.5,  0.5, -0.5)
    # Bawah (-Y)
    glNormal3f(0.0, -1.0, 0.0)
    glVertex3f(-0.5, -0.5, -0.5)
    glVertex3f( 0.5, -0.5, -0.5)
    glVertex3f( 0.5, -0.5,  0.5)
    glVertex3f(-0.5, -0.5,  0.5)
    glEnd()

def draw_cylinder(radius=0.5, length=1.0, slices=32):
    """Menggambar silinder dengan sumbu memanjang di Z (siap pakai untuk ban)."""
    half_len = length / 2.0

    # 1. Dinding melingkar tabung
    glBegin(GL_QUAD_STRIP)
    for i in range(slices + 1):
        angle = 2.0 * math.pi * i / slices
        nx = math.cos(angle)
        ny = math.sin(angle)
        x = radius * nx
        y = radius * ny
        glNormal3f(nx, ny, 0.0)
        glVertex3f(x, y,  half_len)
        glVertex3f(x, y, -half_len)
    glEnd()

    # 2. Tutup depan (+Z)
    glBegin(GL_TRIANGLE_FAN)
    glNormal3f(0.0, 0.0, 1.0)
    glVertex3f(0.0, 0.0, half_len)
    for i in range(slices + 1):
        angle = 2.0 * math.pi * i / slices
        glVertex3f(radius * math.cos(angle), radius * math.sin(angle), half_len)
    glEnd()

    # 3. Tutup belakang (-Z)
    glBegin(GL_TRIANGLE_FAN)
    glNormal3f(0.0, 0.0, -1.0)
    glVertex3f(0.0, 0.0, -half_len)
    for i in range(slices + 1):
        angle = -2.0 * math.pi * i / slices
        glVertex3f(radius * math.cos(angle), radius * math.sin(angle), -half_len)
    glEnd()

def draw_sphere(radius=1.0, slices=24, stacks=16):
    """Menggambar bola 3D menggunakan koordinat bola parametrik (stacks & slices)."""
    for i in range(stacks):
        phi1 = math.pi * i / stacks
        phi2 = math.pi * (i + 1) / stacks

        y1 = math.cos(phi1)
        r1 = math.sin(phi1)
        y2 = math.cos(phi2)
        r2 = math.sin(phi2)

        glBegin(GL_QUAD_STRIP)
        for j in range(slices + 1):
            theta = 2.0 * math.pi * j / slices
            cos_t = math.cos(theta)
            sin_t = math.sin(theta)

            nx1, ny1, nz1 = r1 * cos_t, y1, r1 * sin_t
            nx2, ny2, nz2 = r2 * cos_t, y2, r2 * sin_t

            glNormal3f(nx1, ny1, nz1)
            glVertex3f(radius * nx1, radius * ny1, radius * nz1)

            glNormal3f(nx2, ny2, nz2)
            glVertex3f(radius * nx2, radius * ny2, radius * nz2)
        glEnd()

def create_text_texture(text, font_size=96, color=(255, 255, 255)):
    """Merender teks 2D dengan latar transparan menjadi tekstur OpenGL."""
    font = pygame.font.SysFont("arial", font_size, bold=True)
    surface = font.render(text, True, color).convert_alpha()
    width, height = surface.get_size()
    data = pygame.image.tobytes(surface, "RGBA", True)

    tex_id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, tex_id)
    glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE)
    glTexImage2D(
        GL_TEXTURE_2D, 0, GL_RGBA, width, height, 0,
        GL_RGBA, GL_UNSIGNED_BYTE, data
    )
    glBindTexture(GL_TEXTURE_2D, 0)
    return tex_id

def draw_textured_quad(tex_id, width, height):
    """Menempelkan tekstur ke bidang datar 2D menghadap +Z."""
    if tex_id is None:
        return
    hw, hh = width / 2.0, height / 2.0

    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, tex_id)
    glColor4f(1.0, 1.0, 1.0, 1.0)

    glBegin(GL_QUADS)
    glNormal3f(0.0, 0.0, 1.0)
    glTexCoord2f(0.0, 0.0); glVertex3f(-hw, -hh, 0.0)
    glTexCoord2f(1.0, 0.0); glVertex3f( hw, -hh, 0.0)
    glTexCoord2f(1.0, 1.0); glVertex3f( hw,  hh, 0.0)
    glTexCoord2f(0.0, 1.0); glVertex3f(-hw,  hh, 0.0)
    glEnd()

    glBindTexture(GL_TEXTURE_2D, 0)
    glDisable(GL_TEXTURE_2D)