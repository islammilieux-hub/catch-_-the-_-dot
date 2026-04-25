# لعبة جمع النقاط وتجنب العدو
# استدعاء مكتبات
import pygame
import random
pygame.init()
# انشاء نافذة
# طول وعرض النافذة
length = 400
withe = 300
screen = pygame.display.set_mode((length,withe))
name_first_game = pygame.display.set_caption("catch the dot")
#احداثيات المربع الاول ولونه
x_square = 200
y_square = 160
color_square = ((255,255,255))
# احداثيات النقطة ولونها
x_point = 30
y_point = 30
color_point = ((0,0,255))
enemy_speed_x = 0.001
enemy_speed_y = 0.001
# انشاء عداد للنقاط
score = 0
font = pygame.font.SysFont(None,36)
# احداثيات المربع الثاني
square_enemy_x = 50
square_enemy_y = 50
color_enemy = (0,255,0)
# متغير game over
game_over = False
# انشاء حلقة اللعبة game loop
running = True
while running:
# مسح الشاشة
 screen_fill = screen.fill((0,0,0))
# انشاء لون للنافذة
 color_display= screen.fill((255,0,0))
# انشاء مربع في النافذة
 square = pygame.draw.rect(screen,color_square,(x_square,y_square,50, 50))
 point = pygame.draw.rect(screen,color_point,(x_point,y_point,20,20))
# انشاء مربع للعدو 
 square_enemy = pygame.draw.rect(screen, color_enemy , (square_enemy_x , square_enemy_y ,50 ,50))
# انشاء العداد
 text = font.render("score: " + str(score),True,(255,255,255))
 screen_blit =  screen.blit(text,(10,10))
# انشاء حلقة لمراقبة الاحداث
 for event in pygame.event.get():
# اغلاق النافذة
       if event.type == pygame.QUIT:
            running = False   
# التحكم بالمربع
 keys = pygame.key.get_pressed()
 if keys[pygame.K_LEFT]:
     x_square -= 0.1
 if keys[pygame.K_RIGHT]:
     x_square += 0.1
 if keys[pygame.K_UP]:
     y_square -= 0.1
 if keys[pygame.K_DOWN]:
     y_square += 0.1
 if event.type == pygame.MOUSEBUTTONDOWN :
  if screen_bouton.collidepoint(event.pos): 
      game_over = False
      x_square = 200
      y_square = 160
      square_enemy_x = 50
      square_enemy_y = 50
              
 square_enemy_x += enemy_speed_x
 square_enemy_y += enemy_speed_y
 square_enemy_x -= enemy_speed_x
 square_enemy_y -= enemy_speed_y
# التصادم
 if square.colliderect(point):
    x_point = random.randint(0,350)
    y_point = random.randint(0,250)
# احتساب عدد النقاط عندالتصادم
    score +=1
    enemy_speed_x = 0.001 + (score * 0.001)
    enemy_speed_y = 0.001 + (score * 0.001)
# زيادة سرعة العدو   
 # مطاردة اللاعب
 if square_enemy_x < x_square :
     square_enemy_x += enemy_speed_x
 if square_enemy_x > x_square :
     square_enemy_x -= enemy_speed_x
 if square_enemy_y < y_square :
     square_enemy_y += enemy_speed_y
 if square_enemy_y > y_square :
     square_enemy_y -= enemy_speed_y
# وضع حدود للعدو
 if square_enemy_x > 350:
     square_enemy_x = 350
 if square_enemy_y > 250:
     square_enemy_y = 250
 if square_enemy_x < 0 :
     square_enemy_x = 0
 if square_enemy_y < 0 :
     square_enemy_y = 0
 # وضع حدود للاعب
 if x_square > 350:
     x_square = 350
 if y_square > 250:
     y_square = 250
 if x_square < 0 :
     x_square = 0
 if y_square < 0 :
     y_square = 0
 # اصطدام العدو بلااعب
 if square.colliderect(square_enemy):
    game_over = True
# عرض game over
 if game_over :
     dd = pygame.font.Font(None,60)
     bb = dd.render("GAME OVER",True,(0,255,255))
     screen.blit(bb,(100,120))
# انشاء زر اعدة اللعب
     screen_bouton = pygame.draw.rect(screen,(255,0,255),(160,170,140,50))
     bouton_font = pygame.font.Font(None,40)
     bouton_text = bouton_font.render("RECTART",True,(0,0,255))
     screen_blit_bouton = screen.blit(bouton_text,(170,180))
# رسم بوتون في نافذة
# اعادة رسم كل شيئ
     x_square = 200
     y_square = 160
     square_enemy_x = 50
     square_enemy_y = 50
     enemy_speed_x = 0.001
     enemy_speed_y = 0.001
     score = 0

 pygame.display.update()
    

    

     
  