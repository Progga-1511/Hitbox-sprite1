import pygame, random


pygame.init()

screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Funny Wall Hit.")

font = pygame.font.SysFont(None, 36)

wall_msg = ["Ouch! 😑", "Boom 💥", "Wall says NO!!!", "Again ?! 🤦🏻", "Hey, it's not nice !", "Can't break the 4rth wall ?!"]
hit_msg = ["Hey bro, what's up 😎", "Don't hit me 😑", "Seriously bro ?!", "Stop it !"]

colors = [
    pygame.Color("red"),
    pygame.Color("green"),
    pygame.Color("blue"),
    pygame.Color("yellow"),
    pygame.Color("purple4"),
    pygame.Color("lightblue"),
    pygame.Color("cyan"),
    pygame.Color('pink3'),
    pygame.Color("grey"),
    pygame.Color("orange"),
    pygame.Color("antiquewhite"),
    pygame.Color("maroon4"),
    pygame.Color("midnightblue"),
    pygame.Color("mediumpurple1"),
    pygame.Color("olivedrab3"),
    pygame.Color("palevioletred"),
    pygame.Color("paleturquoise4"),
    pygame.Color("palevioletred4"),
    pygame.Color("salmon"),
    pygame.Color("violetred4"),
    pygame.Color("yellowgreen"),
    pygame.Color("pink1"),
    pygame.Color("indianred3")
]

textColor = [
    pygame.Color("white"),
    pygame.Color("black")
]

rect = pygame.Rect(100, 100, 30, 20)
dx, dy = 3, 3

circle_x, circle_y = 50, 200
circle_radius = 15
circle_dx = 2

bg_color = pygame.Color("black")
text_surface = None

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    rect.x += dx
    rect.y += dy

    circle_x += circle_dx
    if circle_x <= circle_radius or circle_x >= 500 - circle_radius:
        circle_dx = -circle_dx

    if rect.left <= 0 or rect.right >= 500:
        dx = -dx
        bg_color = random.choice(colors)
        text_surface = font.render(random.choice(wall_msg), True, pygame.Color(random.choice(textColor)))

    if rect.top <= 0 or rect.bottom >= 400:
        dy = -dy
        bg_color = random.choice(colors)
        text_surface = font.render(random.choice(wall_msg), True, pygame.Color("white"))

    circle_rect = pygame.Rect(circle_x - circle_radius, circle_y - circle_radius, circle_radius * 2, circle_radius * 2)

    if rect.colliderect(circle_rect):
        text_surface = font.render(random.choice(hit_msg), True, pygame.Color("white"))

    screen.fill(bg_color)
    pygame.draw.rect(screen, pygame.Color("white"), rect)
    pygame.draw.circle(screen, pygame.Color("black"), (circle_x, circle_y), circle_radius)

    if text_surface:
        text_rect = text_surface.get_rect(center=(250, 200))

        screen.blit(text_surface, text_rect)

    pygame.display.update()
    clock.tick(120)

pygame.quit()