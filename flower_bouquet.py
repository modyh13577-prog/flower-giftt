import pygame as pg
import numpy as np
pg.init()
screen = pg.display.set_mode((800,600))
pg.display.set_caption("Flower Bouquet")
running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill((15, 12, 25))
    pg.display.flip()    
pg.quit()