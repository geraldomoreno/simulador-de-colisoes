import pygame
import random
import numpy as np
import pygame.gfxdraw

class Mundo:
    def __init__(self, dimensoes, dt):
        self.tela = dimensoes
        self.dt = dt
        self.objetos = []

    def adicionar(self, p):
        self.objetos.append(p)

    def atualizar(self):
        for p in self.objetos:
            p.mov()
            self.colidir_parede(p)

        n = len(self.objetos)
        for i in range(n):
            for j in range(i + 1, n):
                self.colidir_particulas(self.objetos[i], self.objetos[j])

    def colidir_parede(self, p):
        if p.x + p.r > self.tela[0]:
            p.x = self.tela[0] - p.r
            p.vx *= -1
        elif p.x - p.r < 0:
            p.x = p.r
            p.vx *= -1

        if p.y + p.r > self.tela[1]:
            p.y = self.tela[1] - p.r
            p.vy *= -1
        elif p.y - p.r < 0:
            p.y = p.r
            p.vy *= -1

    def colidir_particulas(self, a, b):
        dx = a.x - b.x
        dy = a.y - b.y
        dist = np.sqrt(dx**2 + dy**2)

        if dist < a.r + b.r:
            sobra = (a.r + b.r - dist) / 2
            direcao = np.array([dx, dy]) / dist

            a.x += direcao[0] * sobra
            a.y += direcao[1] * sobra
            b.x -= direcao[0] * sobra
            b.y -= direcao[1] * sobra

            va = np.array([a.vx, a.vy])
            vb = np.array([b.vx, b.vy])
            n = np.array([dx, dy])

            rel = va - vb
            n_u = n / np.linalg.norm(n)
            proj = np.dot(rel, n_u)

            if proj > 0:
                return

            imp = (2 * proj) / (a.m + b.m)
            a.vx -= imp * b.m * n_u[0]
            a.vy -= imp * b.m * n_u[1]
            b.vx += imp * a.m * n_u[0]
            b.vy += imp * a.m * n_u[1]

class Particula:
    def __init__(self, ambiente, pos, vel, raio, massa):
        self.amb = ambiente
        self.x, self.y = pos
        self.vx, self.vy = vel
        self.r = raio
        self.m = massa
        self.cor = (
            random.randint(80, 255),
            random.randint(80, 255),
            random.randint(80, 255)
        )

    def mov(self):
        self.x += self.vx * self.amb.dt
        self.y += self.vy * self.amb.dt

res = np.asarray([720, 480])
dt = 0.01
amb = Mundo(res, dt)

pygame.init()
tela = pygame.display.set_mode((res[0], res[1]))
pygame.display.set_caption("Simulação de Colisões")

qtd = int(input("Digite o número de partículas: "))

for _ in range(qtd):
    r = random.randint(10, 20)
    m = r ** 3

    x = random.uniform(r, res[0] - r)
    y = random.uniform(r, res[1] - r)

    ang = random.uniform(0, 2*np.pi)
    vel = random.uniform(20, 45)
    vx = vel * np.cos(ang)
    vy = vel * np.sin(ang)

    p = Particula(amb, (x, y), (vx, vy), r, m)
    amb.adicionar(p)

def desenhar(amb):
    for p in amb.objetos:
        pygame.gfxdraw.filled_circle(tela, int(p.x), int(p.y), p.r, p.cor)

rodando = True
while rodando:
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            rodando = False

    tela.fill([0, 30, 80])
    amb.atualizar()
    desenhar(amb)

    pygame.display.flip()

pygame.quit()
