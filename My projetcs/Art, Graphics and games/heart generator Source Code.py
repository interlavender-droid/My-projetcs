import pygame
pygame.init()

width, height = 720, 720
screen = pygame.display.set_mode((width, height))

pygame.display.set_caption("vroom")
pygame.mouse.set_visible(False)

clock = pygame.time.Clock()
palette = [
    (200, 1, 1),    # Maroon
    (255, 1, 127),  # Light Pink (Vivid)
    (200, 200, 200),  # Violet
    (200, 160, 200) # Lavender
]
row = 0
R = 0
G = 0
B = 0
Red = 0
Green = 0
Blue = 0
running = True
sf = 0


while running:
    fade_surface = pygame.Surface((width, height))  # Same size as screen
    fade_surface.set_alpha(2)                       # How fast trail fades (0-255)
    fade_surface.fill((0, 0, 50))                     # Black color
    screen.blit(fade_surface, (0, 0))               # Draw over the screen


    for event in pygame.event.get():
        if event.type == pygame.QUIT or (
            event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
        ):
            running = False

    mouse_x, mouse_y = pygame.mouse.get_pos()
    drawn = False

    for y in range(mouse_y - 45, mouse_y + 31):
        for x in range(mouse_x - 35, mouse_x + 36):
            if 0 <= x < width and 0 <= y < height:
                if -1 * ((x - mouse_x)**2 + (y - mouse_y)**2 - (sf%30)**2)**3 >= 1.3*(sf%30) * ((x - mouse_x)**2 * (y - mouse_y)**3):
                    screen.set_at((x, y), (R, G, B))
                    drawn = True

    if drawn:
        Red += 1
        Green += 1
        Blue += 1
        sf += 1

    pr, pg, pb = palette[row % 4]

    R = Red % pr
    G = Green % pg
    B = Blue % pb

    if R == pr - 1 and G == pg - 1 and B == pb - 1:
        row += 1
        R = 0
        G = 0
        B = 0


         
    pygame.display.flip()
    clock.tick(20)

pygame.quit()