from pygame import *
from random import randint
a = int(input("за кого хотите играть? 0- ева 00 1 - ева 01  2- ева 02?"))           
eva = ""                    
while a != 1 or a != 2 or a != 3:
    
    if a == 0:
        eva = "000-no-bg-preview (carve.photos) (2).png" 
        break
    elif a == 1:
        eva = "eva-no-bg-preview (carve.photos) (1).png" 
        break
    elif a == 2:
        eva = "aska (1)-no-bg-preview (carve.photos).png"
        break
    else:
        a = int(input("за кого хотите играть? 0- ева 00 1 - ева 01  2- ева 02?"))
        print(a)
print(a)
win = display.set_mode((1920,1080))
display.set_caption("догонялки")
background1 = transform.scale(image.load("eva01.jpg"),(1920,1080))
class game_sprite (sprite.Sprite):
    def __init__(self,image1,wall_x,wall_y,size_x,size_y):
        super().__init__()
        self.image1 = image1 
        self.image = transform.scale(image.load(self.image1),(size_x,size_y))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def reset(self):
        win.blit(self.image,(self.rect.x,self.rect.y))
class player(game_sprite):
    def __init__(self,image1,wall_x,wall_y,size_x,size_y,xp): 
        super().__init__(image1,wall_x,wall_y,size_x,size_y)
        self.xp = xp




class enemy(game_sprite):
    def __init__(self,image1,wall_x,wall_y,size_x,size_y): 
        super().__init__(image1,wall_x,wall_y,size_x,size_y)
        self.speed = randint(1,2)
        self.rect.x = randint(30,1820)
        self.rect.y = randint(-8000,-400)
        
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 1100:
            devils.remove(self)
            global lost 
            lost = lost +1
class Bullet(game_sprite):
    def __init__(self,image1,wall_x,wall_y,size_x,size_y): 
        super().__init__(image1,wall_x,wall_y,size_x,size_y)  
        self.speed = 20
        self.rect.x = wall_x
        self.rect.y = wall_y

    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < -1600:
            Bullets.remove(self)
class pliti(enemy):
    def __init__(self,image1,wall_x,wall_y,size_x,size_y,heal):
        super().__init__(image1,wall_x,wall_y,size_x,size_y)
        self.speed = 1
        self.rect.x = randint(30,1820)
        self.rect.y = randint(-7000,-400)
        self.heal = heal
        
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 1100:
            plits.remove(self)
class heal_box(enemy):
    def __init__(self,image1,wall_x,wall_y,size_x,size_y):
        super().__init__(image1,wall_x,wall_y,size_x,size_y,)
        self.speed = 3
        self.rect.x = randint(30,1820)
        self.rect.y = randint(-12000,-400)
        
        
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 1100:
            heal_box.remove(self)
class bulet_box(enemy):
    def __init__(self,image1,wall_x,wall_y,size_x,size_y):
        super().__init__(image1,wall_x,wall_y,size_x,size_y)
        self.speed = 3
        self.rect.x = randint(30,1820)
        self.rect.y = randint(-12000,-400)
        
        
    def update(self):
        self.rect.y += self.speed
        if self.rect.y > 1100:
            bulet_box.remove(self)










# x1 = 870
# y1 = 260
# x2 = 1050
# y2 = 400
finish = False
lost = 0
goal = 0
kd = 0
bulet = 100
move_down = True
hero = player(eva,870,260,100,100,3)
enemy("cub-no-bg-preview (carve.photos).png",1050,-100,150,150)
enemy("imbapng (1)-no-bg-preview (carve.photos).png",1050,-100,150,150)
enemy("xc (1)-no-bg-preview (carve.photos).png",1050,-100,150,150)
enemy("sakil-no-bg-preview (carve.photos).png",1050,-100,150,150)
pliti("plita-no-bg-preview (carve.photos) (1).png",1050,-100,150,150,6)
mixer.init()
Bistrel = mixer.Sound('evangelion-laser.ogg') 
bum = mixer.Sound('evangelion-laster-explosion-_mp3cut.net_.ogg') 
krik = mixer.Sound('shinji-scream.ogg') 
clock = time.Clock()
FPS = 60
game = True
plits = sprite.Group()
box_buls = sprite.Group()
box_xp = sprite.Group()
devils =  sprite.Group()
Bullets =  sprite.Group()
for devil in range(25): 
    devils.add(enemy("cub-no-bg-preview (carve.photos).png",1050,-100,150,150))
    devils.add(enemy("imbapng (1)-no-bg-preview (carve.photos).png",1050,-100,200,100))
    devils.add(enemy("xc (1)-no-bg-preview (carve.photos).png",1050,-100,150,150))
    devils.add(enemy("03c24b943344c545208156b483e39976 (1)-no-bg-preview (carve.photos).png",1050,-100,150,200))
for plita in range(5): 
    plits.add(pliti("plita-no-bg-preview (carve.photos) (1).png",1050,-100,150,150,6))
for bulet13 in range(5): 
    box_buls.add(bulet_box("bulet-no-bg-preview (carve.photos) (1).png",1050,-100,150,150))
for plita in range(5): 
    box_xp.add(heal_box("heal (1)-fotor-bg-remover-20251216194337 (1).png",1050,-100,150,150))
speed = 10
font.init()
font = font.Font(None,70)
# win1 = font.render("You win!",True,(0, 255, 0))
# lose = font.render("You lose!",True,(255, 0, 0))
win1 = font.render("You win! ",True,(0, 255, 0))
lose = font.render("You lose!" ,True,(255, 0, 0))
lost1 = font.render("Пропущено: "+str(lost),True,(255, 255, 255))
goal1 = font.render("Попал: "+str(goal),True,(255, 255, 255))
bulet_1 = font.render("Пулей: "+str(bulet),True,(255, 255, 255))
heal_points = font.render("Здаровья: "+str(hero.xp),True,(255, 255, 255))
# mixer.init()
# mixer.music.load("Neon_Genesis_Evangelion_-_Opening_63868527.ogg")
# mixer.music.play()
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
    win.blit(background1,(0,0))
    win.blit(lost1, (10, 20)) 
    win.blit(goal1, (10, 70)) 
    win.blit(bulet_1, (10, 130))
    win.blit(heal_points, (10, 180))

    
    lost1 = font.render("Пропущено: "+str(lost),True,(255, 255, 255))  
    goal1 = font.render("Попал: "+str(goal),True,(255, 255, 255))
    bulet_1 = font.render("Пулей: "+str(bulet),True,(255, 255, 255)) 
    heal_points = font.render("Здаровья: "+str(hero.xp),True,(255, 255, 255)) 
    
    if finish != True:
        
            
        
        
        hero.reset()
        devils.draw(win)
        devils.update()
        plits.draw(win)
        plits.update()
        box_buls.draw(win)
        box_buls.update()
        box_xp.draw(win)
        box_xp.update()
        
        keys_pressed = key.get_pressed()
        if keys_pressed[K_SPACE]:
            if kd <= 0 and bulet > 0:
                Bullets.add(Bullet("long (2) (1).png",hero.rect.x ,hero.rect.y,50,150))
                Bistrel.play()
                kd += 35
                bulet -= 1 

        
        if keys_pressed[K_d] and hero.rect.x < 1820:
            hero.rect.x += speed
        if keys_pressed[K_a] and hero.rect.x > 5:
            hero.rect.x -= speed
        if keys_pressed[K_w] and hero.rect.y > 5:
            hero.rect.y -= speed
        if keys_pressed[K_s] and hero.rect.y < 950:
            hero.rect.y += speed
        Bullets.draw(win)
        Bullets.update()
    
        
        for devil1 in devils:
            for Bullet1 in Bullets:
                if sprite.collide_rect(Bullet1,devil1):
                    devils.remove(devil1)
                    Bullets.remove(Bullet1)
                    bum.play()
                    goal += 1
            if sprite.collide_rect(hero,devil1):
                hero.xp -= 1
                devil1.rect.y = -2000
                if hero.xp == 0:
                    win.blit(lose, (800, 500)) 
                    lost = 5
        for plita1 in plits:
            for Bullet1 in Bullets:
                if sprite.collide_rect(Bullet1,plita1):
                    Bullets.remove(Bullet1)
                    bum.play()
                    plita1.heal -= 6
                    if plita1.heal == 0:
                        plits.remove(plita1)
            if sprite.collide_rect(hero,plita1):
                hero.xp -= 1
                plita1.rect.y = -2000

                if hero.xp == 0:
                    win.blit(lose, (800, 500)) 
                    lost = 5
        for bul1 in box_buls:
            if sprite.collide_rect(hero,bul1):
                box_buls.remove(bul1)
                bulet += 25
                
        
        
        
        for xp1 in box_xp:
            if sprite.collide_rect(hero,xp1):
                box_xp.remove(xp1)
                hero.xp += 3
        


    
    
    if lost == 5:
        win.blit(lose, (800, 500)) 
        finish = True
        krik.play()
    if goal == 96 and lost == 4 or goal == 97 and lost == 3 or goal == 98 and lost == 2 or goal == 99 and lost == 1 or goal == 100:
        win.blit(win1, (800, 500))   
    



    if kd > 0  or kd == 0:
        kd -= 1
    display.update()
    clock.tick(FPS)            