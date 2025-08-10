import pygame
pygame.init()
width=500
height=500
screen=pygame.display.set_mode((width,height))
pygame.display.set_caption("welcome to the pygame")
color=pygame.Color("blue")
swidth=50
sheight=50
x=20
y=20
clock=pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
    press=pygame.key.get_pressed()
    if press[pygame.K_LEFT]:
        x-=3
    if press[pygame.K_RIGHT]:
        x+=3
    if press[pygame.K_DOWN]:
        y+=3
    if press[pygame.K_UP]:
        y-=3
    x=min(max(0,x),width-swidth)
    y=min(max(0,y),height-sheight)
    if x==0:
        color=pygame.Color("red")
    elif x==width-swidth:
        color=pygame.Color("yellow")
    elif y==0:
        color=pygame.Color("green")
    elif y==height-sheight:
        color=pygame.Color("purple")
    else:
        color=pygame.Color("blue")
    screen.fill((250,250,250))
    pygame.draw.rect(screen,color,(x,y,swidth,sheight))
    pygame.display.flip()
    clock.tick(90)
    