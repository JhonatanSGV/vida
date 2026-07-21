import pygame
import random
import sys

AW = 800
AH = 800
TC = 20

COL = AW // TC
FIL = AH // TC

C_FONDO = (15, 15, 15)
C_LIN = (40, 40, 40)
C_VIVA = (0, 220, 130)
C_TXT = (230, 230, 230)


def tab_vacio():
    t = []
    for f in range(FIL):
        nf = []
        for c in range(COL):
            nf.append(0)
        t.append(nf)
    return t


def tab_random(p=0.2):
    t = []
    for f in range(FIL):
        nf = []
        for c in range(COL):
            if random.random() < p:
                nf.append(1)
            else:
                nf.append(0)
        t.append(nf)
    return t


def vecinos(t, f, c):
    n = 0
    for df in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if df == 0 and dc == 0:
                continue
            fv = f + df
            cv = c + dc
            if 0 <= fv < FIL and 0 <= cv < COL:
                if t[fv][cv] == 1:
                    n += 1
    return n


def siguiente_gen(t):
    nt = tab_vacio()
    for f in range(FIL):
        for c in range(COL):
            v = vecinos(t, f, c)
            act = t[f][c]
            if act == 1:
                nt[f][c] = 1 if v in (2, 3) else 0
            else:
                nt[f][c] = 1 if v == 3 else 0
    return nt


def dibujar_tab(pant, t):
    pant.fill(C_FONDO)
    for f in range(FIL):
        for c in range(COL):
            if t[f][c] == 1:
                r = pygame.Rect(c * TC, f * TC, TC, TC)
                pygame.draw.rect(pant, C_VIVA, r)
    for c in range(COL + 1):
        x = c * TC
        pygame.draw.line(pant, C_LIN, (x, 0), (x, AH))
    for f in range(FIL + 1):
        y = f * TC
        pygame.draw.line(pant, C_LIN, (0, y), (AW, y))


def dibujar_info(pant, fnt, gen, on, vel):
    est = "CORRIENDO (ESPACIO)" if on else "PAUSADO (ESPACIO)"
    txt = f"Gen: {gen}   |   {est}   |   Vel: {vel} FPS"
    s = fnt.render(txt, True, C_TXT)
    bg = pygame.Surface((s.get_width() + 20, 30))
    bg.set_alpha(180)
    bg.fill((0, 0, 0))
    pant.blit(bg, (5, 5))
    pant.blit(s, (15, 10))


def main():
    pygame.init()
    pant = pygame.display.set_mode((AW, AH))
    pygame.display.set_caption("Juego de la Vida de Conway")
    rel = pygame.time.Clock()
    fnt = pygame.font.SysFont("Arial", 18)

    t = tab_vacio()
    on = False
    gen = 0
    vel = 10

    activo = True

    while activo:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                activo = False

            elif e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    activo = False
                elif e.key == pygame.K_SPACE:
                    on = not on
                elif e.key == pygame.K_r:
                    t = tab_vacio()
                    on = False
                    gen = 0
                elif e.key == pygame.K_g:
                    t = tab_random()
                    on = False
                    gen = 0
                elif e.key == pygame.K_UP:
                    vel = min(vel + 5, 60)
                elif e.key == pygame.K_DOWN:
                    vel = max(vel - 5, 1)

            elif e.type == pygame.MOUSEBUTTONDOWN:
                if e.button == 1:
                    mx, my = pygame.mouse.get_pos()
                    c = mx // TC
                    f = my // TC
                    if 0 <= f < FIL and 0 <= c < COL:
                        t[f][c] = 1 - t[f][c]

        bm = pygame.mouse.get_pressed()
        if bm[0] and not on:
            mx, my = pygame.mouse.get_pos()
            c = mx // TC
            f = my // TC
            if 0 <= f < FIL and 0 <= c < COL:
                t[f][c] = 1

        if on:
            t = siguiente_gen(t)
            gen += 1

        dibujar_tab(pant, t)
        dibujar_info(pant, fnt, gen, on, vel)
        pygame.display.flip()

        rel.tick(vel)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
