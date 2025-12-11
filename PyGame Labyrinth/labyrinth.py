from pygame import *

# Parent sprite class
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


# Player class
class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed, player_y_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.x_speed = player_x_speed
        self.y_speed = player_y_speed

    def update(self):
        # Horizontal movement
        if (self.rect.x <= win_width - 80 and self.x_speed > 0) or \
           (self.rect.x >= 0 and self.x_speed < 0):
            self.rect.x += self.x_speed

        platforms_touched = sprite.spritecollide(self, barriers, False)
        if self.x_speed > 0:
            for p in platforms_touched:
                self.rect.right = min(self.rect.right, p.rect.left)
        elif self.x_speed < 0:
            for p in platforms_touched:
                self.rect.left = max(self.rect.left, p.rect.right)

        # Vertical movement
        if (self.rect.y <= win_height - 80 and self.y_speed > 0) or \
           (self.rect.y >= 0 and self.y_speed < 0):
            self.rect.y += self.y_speed

        platforms_touched = sprite.spritecollide(self, barriers, False)
        if self.y_speed > 0:
            for p in platforms_touched:
                self.y_speed = 0
                if p.rect.top < self.rect.bottom:
                    self.rect.bottom = p.rect.top
        elif self.y_speed < 0:
            for p in platforms_touched:
                self.y_speed = 0
                self.rect.top = max(self.rect.top, p.rect.bottom)

    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, 15)
        bullets.add(bullet)


# Enemy class
class Enemy(GameSprite):
    side = "left"

    def __init__(self, player_image, player_x, player_y, size_x, size_y, speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.speed = speed

    def update(self):
        if self.rect.x <= 500:
            self.side = "right"
        if self.rect.x >= win_width - 85:
            self.side = "left"

        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed


# Bullet class
class Bullet(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.speed = speed

    def update(self):
        self.rect.x += self.speed
        if self.rect.x > win_width + 10:
            self.kill()


# Window setup
win_width = 1020
win_height = 550
display.set_caption("Labyrinth")
window = display.set_mode((win_width, win_height))
back = (211, 211, 211)

# Groups
barriers = sprite.Group()
bullets = sprite.Group()
monsters = sprite.Group()

# Walls
w1 = GameSprite('platform2.png', win_width / 1.774 - win_width / 2, win_height / 1.26, 300, 35)
w2 = GameSprite('platform2_v.png', 470, 340, 35, 400)
w3 = GameSprite('platform3.png', win_width / 2 - win_width / 3, win_height / 1.65, 336, 35)
w4 = GameSprite('platform4.png', win_width / 3 - win_width / 3, win_height / 5, 340, 35)
w5 = GameSprite('platform3_v.png', 330, -255, 35, 400)
w6 = GameSprite('platform5_v.png', 65, 246, 35, 200)
w7 = GameSprite('platform6.png', win_width / 1.774 - win_width / 2, win_height / 2.5, 430, 35)
w8 = GameSprite('platform6_v.png', 470, 80, 35, 173)
w9 = GameSprite('platform7.png', win_width / 1.3 - win_width / 3.58, win_height / 6.9, 330, 35)
w10 = GameSprite('platform8.png', win_width / 1.1 - win_width / 5, win_height / 2.5, 330, 35)
w11 = GameSprite('platform7_v.png', 700, 221, 35, 155)
w12 = GameSprite('platform9.png', win_width / 1.25 - win_width / 9, win_height / 1.6, 230, 35)

# Add walls
for w in [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12]:
    barriers.add(w)

# Sprites
packman = Player('hero.png', 5, win_height - 60, 60, 60, 0, 0)
monster = Enemy('cyborg.png', win_width - 150, 380, 70, 70, 5)
monster2 = Enemy('cyborg2.png', win_width - 300, 10, 70, 70, 5)
portal_sprite = GameSprite('pac-1.png', win_width - 295, win_height - 300, 80, 80)
portal_sprite2 = GameSprite('pac-2.png', win_width - 1030, win_height - 550, 80, 80)
final_sprite = GameSprite('final_sprite.png', win_width - 760, win_height - 550, 80, 80)

monsters.add(monster)
monsters.add(monster2)

# Game loop
finish = False
run = True
while run:
    time.delay(50)
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_LEFT:
                packman.x_speed = -5
            elif e.key == K_RIGHT:
                packman.x_speed = 5
            elif e.key == K_UP:
                packman.y_speed = -5
            elif e.key == K_DOWN:
                packman.y_speed = 5
            elif e.key == K_SPACE:
                packman.fire()
        elif e.type == KEYUP:
            if e.key in [K_LEFT, K_RIGHT]:
                packman.x_speed = 0
            if e.key in [K_UP, K_DOWN]:
                packman.y_speed = 0

    if not finish:
        window.fill(back)

        packman.update()
        bullets.update()

        packman.reset()
        bullets.draw(window)
        barriers.draw(window)
        portal_sprite.reset()
        portal_sprite2.reset()
        final_sprite.reset()

        if not sprite.groupcollide(monsters, bullets, True, True):
            monsters.update()
            monsters.draw(window)

        sprite.groupcollide(bullets, barriers, True, False)

        if sprite.spritecollide(packman, monsters, False):
            finish = True
            img = image.load('game-over_1.png')
            d = img.get_width() // img.get_height()
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_height * d, win_height)), (0, 0))

        if sprite.collide_rect(packman, portal_sprite):
            packman = Player('hero.png', 5, win_height - 550, 60, 60, 0, 0)

        if sprite.collide_rect(packman, final_sprite):
            finish = True
            img = image.load('thumb.png')
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_height, win_height)), (160, 0))

    display.update()