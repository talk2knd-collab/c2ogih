import pygame
pygame.init()

WIDTH=600
HEIGHT=600

screen=pygame.display.set_mode((WIDTH,HEIGHT))

class Rect:
    def __init__(self,x,y,w,h,color):
        self.x=x
        self.y=y
        self.w=w
        self.h=h
        self.color=color
        self.dim=(self.x,self.y,self.w,self.h)
        self.screen=screen
    def draw(self):
        pygame.draw.rect(self.screen,self.color,self.dim)

rect1=Rect(50,70,90,180,"red")
rect2=Rect(100,150,90,180,"blue")
rect3=Rect(150,230,90,180,"yellow")
rect4=Rect(200,310,90,180,"purple")

        
    


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

    screen.fill("white")
    rect1.draw()
    rect2.draw()
    rect3.draw()
    rect4.draw()
    pygame.display.update()

