# Proyecto Final – Juego en Python 
# Nombre: Brandon Daniel Aldana Rodriguez 
# Juego: Platform Cube
# Fecha: 25/10/2025 
# Carrera: Ingeniería en Sistemas
import pygame
import sys
import json
import os

pygame.init()

# --- CONFIGURACIÓN GENERAL ---
ANCHO, ALTO = 800, 600
FPS = 60
COLOR_JUGADOR = (255, 80, 80)
COLOR_PLATAFORMA = (50, 180, 50)
COLOR_META = (255, 215, 0)
FUENTE = pygame.font.SysFont("Consolas", 28, bold=True)

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego de Plataformas - Proyecto Final")

# --- FUNCIONES AUXILIARES --- #
def mostrar_texto(texto, x, y, color=(0, 0, 0)):
    render = FUENTE.render(texto, True, color)
    pantalla.blit(render, (x, y))

def guardar_estadisticas(puntuacion, archivo="estadisticas.json"):
    data = {"mejor_puntaje": puntuacion}
    with open(archivo, "w") as f:
        json.dump(data, f)

def cargar_estadisticas(archivo="estadisticas.json"):
    if os.path.exists(archivo):
        with open(archivo, "r") as f:
            data = json.load(f)
        return data.get("mejor_puntaje", 0)
    return 0

def mostrar_mensaje(mensaje):
    pantalla.fill((255, 255, 255))
    mostrar_texto(mensaje, 200, 250)
    mostrar_texto("Presiona una tecla para continuar...", 150, 320)
    pygame.display.flip()
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                esperando = False

# --- MENÚ PRINCIPAL --- #
def mostrar_menu():
    mejor = cargar_estadisticas()
    while True:
        pantalla.fill((240, 240, 240))
        mostrar_texto("Platform Cube", 250, 120, (20, 20, 100))
        mostrar_texto("1. Iniciar partida", 300, 250)
        mostrar_texto("2. Reglas del juego", 300, 300)
        mostrar_texto("3. Salir", 300, 350)
        mostrar_texto(f"Mejor puntuación: {mejor}", 270, 450, (100, 0, 0))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    jugar()
                    mejor = cargar_estadisticas()
                elif event.key == pygame.K_2:
                    mostrar_reglas()
                elif event.key == pygame.K_3:
                    pygame.quit()
                    sys.exit()

def mostrar_reglas():
    mostrando = True
    while mostrando:
        pantalla.fill((255, 255, 255))
        mostrar_texto("Reglas del juego de plataformas:", 160, 120)
        mostrar_texto("- Usa ← → para moverte", 200, 180)
        mostrar_texto("- Usa ESPACIO para saltar", 200, 210)
        mostrar_texto("- Llega a la meta dorada para ganar puntos", 200, 240)
        mostrar_texto("- Cada nivel vale 100 puntos", 200, 270)
        mostrar_texto("- Si caes, pierdes todo el progreso", 200, 300)
        mostrar_texto("Presiona ESC para volver al menú", 200, 360, (100, 0, 0))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                mostrando = False

# --- DEFINICIÓN DE NIVELES --- #
niveles = [
    {
        "plataformas": [
            pygame.Rect(0, 560, 800, 40),
            pygame.Rect(200, 450, 200, 20),
            pygame.Rect(500, 350, 200, 20),
        ],
        "meta": pygame.Rect(700, 300, 40, 40),
        "fondo": (135, 206, 235),
    },
    {
        "plataformas": [
            pygame.Rect(0, 560, 800, 40),
            pygame.Rect(100, 480, 150, 20),
            pygame.Rect(350, 400, 150, 20),
            pygame.Rect(600, 320, 150, 20),
        ],
        "meta": pygame.Rect(720, 250, 40, 40),
        "fondo": (180, 220, 255),
    },
    {
        "plataformas": [
            pygame.Rect(0, 560, 800, 40),
            pygame.Rect(150, 480, 100, 20),
            pygame.Rect(350, 420, 100, 20),
            pygame.Rect(550, 360, 100, 20),
            pygame.Rect(350, 300, 100, 20),
        ],
        "meta": pygame.Rect(750, 240, 40, 40),
        "fondo": (200, 230, 255),
    },
    {
        "plataformas": [
            pygame.Rect(0, 560, 800, 40),
            pygame.Rect(100, 500, 80, 20),
            pygame.Rect(250, 440, 80, 20),
            pygame.Rect(400, 380, 80, 20),
            pygame.Rect(550, 320, 80, 20),
            pygame.Rect(700, 260, 80, 20),
        ],
        "meta": pygame.Rect(740, 200, 40, 40),
        "fondo": (220, 220, 255),
    },
    {
        "plataformas": [
            pygame.Rect(0, 560, 800, 40),
            pygame.Rect(150, 500, 70, 20),
            pygame.Rect(300, 430, 70, 20),
            pygame.Rect(450, 360, 70, 20),
            pygame.Rect(600, 290, 70, 20),
            pygame.Rect(700, 220, 70, 20),
        ],
        "meta": pygame.Rect(740, 150, 40, 40),
        "fondo": (245, 230, 255),
    }
]

# --- FUNCIÓN PRINCIPAL DE JUEGO --- #
def jugar():
    reloj = pygame.time.Clock()
    puntuacion = 0
    nivel_actual = 0
    total_niveles = len(niveles)

    while nivel_actual < total_niveles:
        data = niveles[nivel_actual]
        plataformas = data["plataformas"]
        meta = data["meta"]
        fondo = data["fondo"]

        jugador = pygame.Rect(50, 500, 40, 40)
        velocidad_y = 0
        en_suelo = False
        jugando = True

        while jugando:
            reloj.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_LEFT]:
                jugador.x -= 5
            if teclas[pygame.K_RIGHT]:
                jugador.x += 5
            if teclas[pygame.K_SPACE] and en_suelo:
                velocidad_y = -15
                en_suelo = False

            # Gravedad
            velocidad_y += 0.8
            jugador.y += velocidad_y

            # Colisiones
            en_suelo = False
            for p in plataformas:
                if jugador.colliderect(p) and velocidad_y >= 0:
                    jugador.bottom = p.top
                    velocidad_y = 0
                    en_suelo = True

            # Verificar caída
            if jugador.y > ALTO:
                mostrar_mensaje("Has caído. Intenta nuevamente.")
                return

            # Verificar meta
            if jugador.colliderect(meta):
                puntuacion += 100
                mostrar_mensaje(f"Nivel {nivel_actual + 1} completado. +100 puntos")
                nivel_actual += 1
                jugando = False

            # Dibujar
            pantalla.fill(fondo)
            for p in plataformas:
                pygame.draw.rect(pantalla, COLOR_PLATAFORMA, p)
            pygame.draw.rect(pantalla, COLOR_META, meta)
            pygame.draw.rect(pantalla, COLOR_JUGADOR, jugador)
            mostrar_texto(f"Nivel {nivel_actual + 1}/{total_niveles}", 20, 20)
            mostrar_texto(f"Puntuación: {puntuacion}", 600, 20, (100, 0, 0))
            pygame.display.flip()

    # Si completa todos los niveles
    mostrar_mensaje(f"Has completado los 5 niveles. Puntuación final: {puntuacion}")
    mejor = cargar_estadisticas()
    if puntuacion > mejor:
        guardar_estadisticas(puntuacion)
        mostrar_mensaje("Nuevo récord personal guardado.")

# --- EJECUCIÓN PRINCIPAL --- #
if __name__ == "__main__":
    mostrar_menu()
