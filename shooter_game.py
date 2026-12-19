

from pygame import *
from random import randint 
from time import time as timer
lost = 0
class Gamesprite(sprite.Sprite):
    def __init__(self, p_image, x, y, speed, wid, hei):
        super().__init__()
        self.image = transform.scale(image.load(p_image), (wid, hei))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
class Player(Gamesprite):
    def control_player(self):
        presskeys = key.get_pressed()
        if presskeys[K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if presskeys[K_RIGHT] and self.rect.x < (ww- self.rect.width):
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx - 5, self.rect.top, 15, 15, 20)
        bullets.add(bullet)

class Enemy(Gamesprite):
    def update(self):
        global lost
        self.rect.y += self.speed

        if self.rect.y >= wh:
            self.rect.y = 0
            lost += 1
            self.rect.x = randint(0, ww - self.rect.width)

class Bullet(Gamesprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y <=  0:
            self.kill()
ww = 700
wh = 500
window = display.set_mode((ww, wh))

display.set_caption('shooter')

asteriod1 = Enemy('asteroid.png', randint(0, ww - 65), 0, 2, 65, 65)
asteriod2= Enemy('asteroid.png', randint(0, ww - 65), 10,2, 65, 65)

asteriods = sprite.Group()
asteriods.add(asteriod1)
asteriods.add(asteriod2)


bg = transform.scale(image.load('galaxy.jpg'), (ww, wh))
player = Player('rocket.png',50, 415, 5, 80, 80)
monster1 = Enemy('ufo.png', randint(0, ww - 65), 0, 2, 65, 65)
monster2 = Enemy('ufo.png', randint(0, ww - 65), 10, 2, 65, 65)
monster3 = Enemy('ufo.png', randint(0, ww - 65), 30, 2, 65, 65)
monster4 = Enemy('ufo.png', randint(0, ww - 65), 20, 2, 65, 65)
monster5 = Enemy('ufo.png', randint(0, ww - 65), 50, 2, 65, 65)
monsters = sprite.Group()
monsters.add(monster1)
monsters.add(monster2)
monsters.add(monster3)
monsters.add(monster4)
monsters.add(monster5)
bullets =  sprite.Group()
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
num_fire = 5
real_time = False

game = True
clock = time.Clock()
fps = 60
finish = False

kick = mixer.Sound('fire.ogg')

font.init()
score = 0
font1 = font.SysFont("Arial", 70)
win = font1.render('You won!', True, (255, 215, 0))
lose = font1.render('You lost!', True, (255, 215, 0))
style = font.SysFont("Arial", 36)
text_lose = style.render('Missed' + str(lost), 1, (225, 255, 255))
text_win = style.render('score' + str(score), 1, (225, 255, 255))

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire > 0 and real_time == False:
                    num_fire -= 1
                    player.fire()
                    kick.play()
                if num_fire <= 0 and real_time == False:
                    last_time = timer()
                    real_time = True
                
    if finish != True:
        window.blit(bg,(0, 0))
        player.reset()
        player .control_player()
        monsters.draw(window)
        monsters.update()
        bullets.draw(window)
        bullets.update()
        asteriods.draw(window)
        asteriods.update()
        text_lose = style.render('Missed:' + str(lost), 1, (225, 255, 255))
        text_win = style.render('score:' + str(score), 1, (225, 255, 255))
        
        window.blit(text_lose, (10,20))
        window.blit(text_win,(40,50))
        if real_time == True:
            now_time = timer()
            if now_time - last_time < 3:
                reload_text = font1.render('Wait, reloading',1,(150, 0, 0))
                window.blit(reload_text,(260, 460))
            else:
                num_fire = 5
                real_time = False   


        
        sprites_list = sprite.groupcollide(monsters, bullets, True, True)  
        for s in sprites_list:
            score += 1 
            m = Enemy('ufo.png', randint(0, ww - 65), 0, 2, 65, 65)
            monsters.add(m)

        if score >= 10:
            finish = True
            window.blit(win,(200,200))

        collide_list = sprite.spritecollide(player, monsters, False)
        collide_list_asteriod = sprite.spritecollide(player, asteriods, False)
        if lost >= 3 or collide_list != [] or collide_list_asteriod != []:
            finish = True
            window.blit(lose,(200,200))



    display.update()
    clock.tick(fps)
