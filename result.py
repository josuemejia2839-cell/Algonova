from pygame import *
from random import randint

# ================= INICIALIZACIÓN =================
init()

# ================= MÚSICA Y SONIDOS =================
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play(-1)
mixer.music.set_volume(0.5)
fire_sound = mixer.Sound('fire.ogg')

# ================= FUENTES (GANASTE / PERDISTE EN CURSIVA) =================
font_big = font.SysFont("arial", 70, italic=True)
lose_text = font_big.render("¡PERDISTE!", True, (255, 60, 60))
win_text = font_big.render("¡GANASTE!", True, (60, 255, 60))

font_small = font.SysFont("arial", 36)

# ================= IMÁGENES =================
img_back = "galaxy.jpg"
img_hero = "rocket.png"
img_bullet = "bullet.png"
img_enemy = "ufo.png"

# ================= VARIABLES =================
score = 0
lives = 3

enemy_speed = 2
speed_timer = 0
speed_interval = 300

# ================= VENTANA =================
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("Shooter Infinito")
background = transform.scale(image.load(img_back), (win_width, win_height))

# ================= CLASE BASE =================
class GameSprite(sprite.Sprite):
    def __init__(self, image_name, x, y, w, h, speed):
        super().__init__()
        self.image = transform.scale(image.load(image_name), (w, h))
        self.speed = speed
        self.rect = self.image.get_rect(topleft=(x, y))

    def reset(self):
        window.blit(self.image, self.rect)

# ================= JUGADOR =================
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx - 7, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

# ================= ENEMIGO =================
class Enemy(GameSprite):
    def update(self):
        global lives
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.kill()
            lives -= 1

# ================= BALA =================
class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

# ================= OBJETOS =================
ship = Player(img_hero, 300, win_height - 100, 80, 100, 10)

monsters = sprite.Group()
bullets = sprite.Group()

def spawn_enemy():
    monsters.add(
        Enemy(
            img_enemy,
            randint(80, win_width - 80),
            -40,
            80,
            50,
            enemy_speed
        )
    )

for _ in range(5):
    spawn_enemy()

# ================= JUEGO =================
run = True
finish = False
clock = time.Clock()

while run:
    clock.tick(60)

    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                ship.fire()

    if not finish:
        window.blit(background, (0, 0))

        speed_timer += 1
        if speed_timer >= speed_interval:
            speed_timer = 0
            enemy_speed += 1
            spawn_enemy()

        window.blit(font_small.render(f"Puntaje: {score}", True, (255, 255, 255)), (10, 20))
        window.blit(font_small.render(f"Vidas: {lives}", True, (255, 255, 255)), (10, 50))

        ship.update()
        monsters.update()
        bullets.update()

        hits = sprite.groupcollide(monsters, bullets, True, True)
        for _ in hits:
            score += 1
            spawn_enemy()

        if lives <= 0:
            finish = True
            window.blit(lose_text, (150, 200))

        if score >= 20:
            finish = True
            window.blit(win_text, (150, 200))

        ship.reset()
        monsters.draw(window)
        bullets.draw(window)

        display.update()

    time.delay(20)