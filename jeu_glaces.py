"""
 ███  █      ███   ███  █████                █   █  ███  █   █ █████ ████    
█ ░░░ █░    █ ░░█ █ ░░░ █░░░░░               ██ ██░█ ░░█ █░ █ ░█░░░░░█░░░█   
█░ ██░█░░   █████░█░ ░░░████░░░              █░█ █░█████░███ ░ ████░░████░░  
█░░ █░█░░   █░░░█░█░░   █░░░░                █░░░█░█░░░█░█░░█ ░█░░░░ █░░█░ ░ 
 ███ ░█████ █░░░█░░███  █████░               █░░ █░█░░░█░█░░░█ █████░█░░░█░  
  ░░░ ░░░░░░ ░░  ░░ ░░░  ░░░░░                ░░  ░░░░  ░░░░  ░ ░░░░░ ░░  ░  
   ░░░  ░░░░░ ░   ░  ░░░  ░░░░░                ░   ░ ░   ░ ░   ░ ░░░░░ ░   ░ 
   Mini-jeu de construction de glaces pour tester tes compétences.
"""

import random
import sys
import pygame

pygame.init()

W, H = 850, 650
SCALE = 2
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()

# Palette
CREAM = (255, 247, 224)
PINK = (255, 177, 190)
DARK_PINK = (218, 112, 137)
BROWN = (111, 69, 54)
DARK = (75, 55, 55)
MINT = (173, 224, 194)
YELLOW = (255, 218, 119)
WHITE = (255, 255, 255)
LAVENDER = (202, 190, 239)
RED = (239, 105, 117)
CHOC = (112, 70, 52)

FONT = pygame.font.SysFont("Arial", 18, bold=True)
SMALL = pygame.font.SysFont("Arial", 13, bold=True)
BIG = pygame.font.SysFont("Arial", 40, bold=True)
TITLE = pygame.font.SysFont("Arial", 28, bold=True)



FLAVORS = {
    "Vanille": (255, 235, 174),
    "Fraise": (247, 139, 158),
    "Chocolat": (133, 87, 64),
    "Pistache": (164, 205, 132),
}
TOPPINGS = {
    "Vermicelles": (245, 112, 143),
    "Chocolat": (100, 61, 48),
    "Cerise": (221, 65, 78),
    "Rien": None,
}
FLAVOR_NAMES = list(FLAVORS)
TOPPING_NAMES = list(TOPPINGS)

def text(surface, value, font, color, center):
    img = font.render(value, True, color)
    surface.blit(img, img.get_rect(center=center))

def pixel_rect(surface, color, rect, border=None, width=2):
    pygame.draw.rect(surface, color, rect)
    if border:
        pygame.draw.rect(surface, border, rect, width)

def draw_background():
    screen.fill(CREAM)
    # Fond en carreaux pastel
    tile = 40
    for y in range(0, H, tile):
        for x in range(0, W, tile):
            if (x // tile + y // tile) % 2 == 0:
                pygame.draw.rect(screen, (255, 241, 220), (x, y, tile, tile))
    pygame.draw.rect(screen, PINK, (0, 0, W, 76))
    pygame.draw.rect(screen, DARK_PINK, (0, 72, W, 5))
    text(screen, "MONTRES MOI CE QUE T'AS DANS LE VENTRE", TITLE, WHITE, (W // 2, 37))

def draw_cone(surface, center, size=1):
    cx, cy = center
    pts = [(cx - 48*size, cy - 15*size),
           (cx + 48*size, cy - 15*size),
           (cx, cy + 112*size)]
    pygame.draw.polygon(surface, (224, 163, 99), pts)
    pygame.draw.polygon(surface, (166, 108, 65), pts, max(1, int(3*size)))
    # quadrillage façon gaufrette
    for offset in range(-35, 40, 18):
        pygame.draw.line(surface, (190, 131, 79),
                         (cx + offset*size, cy - 12*size),
                         (cx + offset*0.42*size, cy + 70*size), max(1, int(2*size)))
    for yy in (12, 34, 56):
        half = (48 - yy*0.43)*size
        pygame.draw.line(surface, (190, 131, 79),
                         (cx-half, cy+yy*size), (cx+half, cy+yy*size),
                         max(1, int(2*size)))

def draw_scoop(surface, center, color, radius=35):
    x, y = center
    # silhouette légèrement pixelisée
    pygame.draw.rect(surface, color, (x-radius+7, y-radius//2, 2*radius-14, radius+radius//2))
    pygame.draw.rect(surface, color, (x-radius//2, y-radius, radius, 2*radius))
    pygame.draw.rect(surface, color, (x-radius+3, y-radius//2+3, 2*radius-6, radius))
    pygame.draw.rect(surface, color, (x-radius//2, y-radius-5, radius, radius*2))
    pygame.draw.rect(surface, tuple(max(0, c-35) for c in color),
                     (x-radius+8, y+radius//2, 2*radius-16, 5))
    pygame.draw.rect(surface, WHITE, (x-radius//2, y-radius//2, 8, 5))

def draw_icecream(surface, flavors, topping, center=(400, 310), size=1):
    cx, cy = center
    draw_cone(surface, (cx, cy+35*size), size)
    if len(flavors) == 1:
        positions = [(cx, cy-14*size)]
    elif len(flavors) == 2:
        positions = [(cx-23*size, cy-5*size), (cx+23*size, cy-5*size)]
    else:
        positions = [(cx, cy-29*size), (cx-29*size, cy+1*size), (cx+29*size, cy+1*size)]
    for pos, flavor in zip(positions, flavors):
        draw_scoop(surface, (int(pos[0]), int(pos[1])), FLAVORS[flavor], int(34*size))
    if topping == "Vermicelles":
        for i in range(13):
            xx = cx + random.Random(i*17+len(flavors)).randint(-35, 35)*size
            yy = cy - 35*size + (i % 5)*8*size
            pygame.draw.rect(surface, RED if i % 2 else CHOC,
                             (int(xx), int(yy), max(2, int(5*size)), max(2, int(3*size))))
    elif topping == "Chocolat":
        pygame.draw.line(surface, CHOC, (cx-24*size, cy-38*size),
                         (cx+20*size, cy-2*size), max(2, int(5*size)))
        pygame.draw.line(surface, CHOC, (cx+18*size, cy-38*size),
                         (cx-18*size, cy-4*size), max(2, int(5*size)))
    elif topping == "Cerise":
        pygame.draw.rect(surface, RED, (int(cx-8*size), int(cy-58*size),
                                        max(5, int(16*size)), max(5, int(16*size))))
        pygame.draw.line(surface, (75, 140, 80), (cx, cy-58*size),
                         (cx+8*size, cy-72*size), max(2, int(3*size)))

def button(rect, label, active=True, color=PINK, font=FONT):
    r = pygame.Rect(rect)
    fill = color if active else (222, 214, 203)
    pygame.draw.rect(screen, fill, r)
    pygame.draw.rect(screen, DARK_PINK if active else (170, 160, 150), r, 3)
    text(screen, label, font, DARK if active else (130, 120, 110), r.center)
    return r

def new_order(round_number):
    count = min(1 + (round_number - 1) // 2, 3)
    return {
        "flavors": random.sample(FLAVOR_NAMES, count),
        "topping": random.choice(TOPPING_NAMES[:-1] if round_number > 1 else TOPPING_NAMES),
    }

def main():
    round_number = 1
    order = new_order(round_number)
    selected_flavors = []
    selected_topping = "Rien"
    message = "Prépare la commande !"
    message_timer = 0
    state = "playing"
    confetti = [(random.randrange(W), random.randrange(H), random.choice([PINK, YELLOW, MINT, LAVENDER]))
                for _ in range(90)]

    running = True
    while running:
        dt = clock.tick(60)
        draw_background()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                if state == "playing":
                    # Choix des parfums
                    for i, flavor in enumerate(FLAVOR_NAMES):
                        r = pygame.Rect(38 + (i % 2)*142, 300 + (i // 2)*52, 128, 40)
                        if r.collidepoint(pos):
                            if flavor in selected_flavors:
                                selected_flavors.remove(flavor)
                            elif len(selected_flavors) < len(order["flavors"]):
                                selected_flavors.append(flavor)
                    # Choix du topping
                    for i, topping in enumerate(TOPPING_NAMES):
                        r = pygame.Rect(38 + i*142, 470, 128, 40)
                        if r.collidepoint(pos):
                            selected_topping = topping
                    # Valider
                    if pygame.Rect(570, 550, 220, 54).collidepoint(pos):
                        correct = (set(selected_flavors) == set(order["flavors"])
                                   and selected_topping == order["topping"])
                        if correct:
                            round_number += 1
                            if round_number > 3:
                                state = "won"
                            else:
                                order = new_order(round_number)
                                selected_flavors = []
                                selected_topping = "Rien"
                                message = "Super champion !!"
                                message_timer = 100
                        else:
                            message = "Oups.gouv, loser ! Réessaie !"
                            message_timer = 140
                elif state == "won":
                    if pygame.Rect(280, 490, 240, 58).collidepoint(pos):
                        round_number = 1
                        order = new_order(round_number)
                        selected_flavors = []
                        selected_topping = "Rien"
                        state = "playing"
                        message = "Nouvelle tournée !"
                        message_timer = 100

        if state == "playing":
            # Panneau de commande
            pixel_rect(screen, WHITE, (25, 100, 340, 145), DARK_PINK, 3)
            text(screen, f"COMMANDE N° {round_number} / 3", FONT, DARK_PINK, (195, 126))
            text(screen, "Parfums :", SMALL, DARK, (75, 160))
            text(screen, " + ".join(order["flavors"]), FONT, BROWN, (205, 160))
            text(screen, "Topping :", SMALL, DARK, (75, 203))
            text(screen, order["topping"], FONT, BROWN, (205, 203))

            # Compteur de progression
            text(screen, "GLACES RÉUSSIES", SMALL, DARK, (610, 112))
            for i in range(3):
                color = MINT if i < round_number-1 else (235, 224, 210)
                pygame.draw.rect(screen, color, (535+i*75, 130, 58, 18))
                pygame.draw.rect(screen, DARK, (535+i*75, 130, 58, 18), 2)

            text(screen, "1. Choisis les parfums", FONT, DARK, (180, 280))

            for i, flavor in enumerate(FLAVOR_NAMES):
                r = pygame.Rect(38 + (i % 2)*142, 300 + (i // 2)*52, 128, 40)
                is_selected = flavor in selected_flavors
                pygame.draw.rect(screen, FLAVORS[flavor], r)
                pygame.draw.rect(screen, DARK_PINK if is_selected else BROWN, r, 4 if is_selected else 2)
                text(screen, flavor, SMALL, DARK, r.center)

            text(screen, f"2. Choisis le topping",
                 FONT, DARK, (220, 445))
            for i, topping in enumerate(TOPPING_NAMES):
                r = pygame.Rect(38 + i*142, 470, 128, 40)
                col = YELLOW if topping == selected_topping else WHITE
                pygame.draw.rect(screen, col, r)
                pygame.draw.rect(screen, DARK_PINK if topping == selected_topping else BROWN,
                                 r, 4 if topping == selected_topping else 2)
                text(screen, topping, SMALL, DARK, r.center)

            # Aperçu de la glace
            pixel_rect(screen, (255, 252, 240), (430, 175, 330, 275), (222, 199, 171), 3)
            text(screen, "TA CRÉATION", FONT, DARK_PINK, (595, 200))
            if selected_flavors:
                draw_icecream(screen, selected_flavors, selected_topping, (595, 310), 1.15)
            else:
                text(screen, "Choisis un parfum !", SMALL, BROWN, (595, 310))

            button((570, 550, 220, 54), "VALIDER LA GLACE", True, MINT)
            if message_timer > 0:
                text(screen, message, SMALL, DARK_PINK, (400, 575))
                message_timer -= 1


        else:
           # Ecran de victoire
            for x, y, color in confetti:
                pygame.draw.rect(screen, color, (x, y, 9, 13))

            text(screen, "BRAVO MON AMOUR !!!", BIG, DARK_PINK, (400, 195))
            text(screen, "Tu as préparé 3 glaces parfaites !", TITLE, DARK, (400, 250))

            draw_icecream(screen, ["Fraise", "Vanille", "Pistache"], "Cerise", (400, 375), 1.35)

            text(screen, "Je crois que tu es prêt maintenant pour en faire pour de vrai...",
                FONT, BROWN, (400, 470))

            button((280, 490, 240, 58), "REJOUER", True, YELLOW)

            # petite animation des confettis
            confetti = [(x, (y+3) % H, c) for x, y, c in confetti]
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
