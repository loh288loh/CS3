from tkinter import Place
from turtle import window_height, window_width
from pygame import *
window = display.set_mode((700, 500))
display.set_caption("Шутер")
kosmos = transform.scale(image.load("galaxy.jpg"),(700, 500))

x1 = 100
y1 = 350
x2 = 50
y2 = 50


mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

rocket = transform.scale(image.load('rocket.png'), (150, 100))
ufo =transform.scale(image.load('ufo.png'), (100, 50))
speed = 7
run = True
clock = time.Clock()
FPS = 50


class Player(sprite.Sprite):
    def update(self):
        keys = key.get_pressed()
        if keys [K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys [K_d] and self.rect.x < window_width - 80:
            self.rect.x += self.speed



while run:
    window.blit(kosmos,(0, 0))
    window.blit(rocket,(x1, y1))



    keys_pressed = key.get_pressed()

    for e in event.get():
        if e.type  == QUIT:
            run = False
        
    if keys_pressed[K_a] and x1 > 5:
        x1 -= speed

    if keys_pressed[K_d] and x1 > 5:
        x1 += speed
        
    if keys_pressed[K_LEFT] and x1 > 5:
        x1 -= speed

    if keys_pressed[K_RIGHT] and x1 > 5:
        x1 += speed
    
    display.update()
    clock.tick(FPS)
