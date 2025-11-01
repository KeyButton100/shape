import pgzrun, random
WIDTH,HEIGHT=500,500
TITLE="Gradient"
print("Hello world.")
def draw():
    print("draw")
    w,h=480,100
    r=0
    g=255
    b=random.randint(0,255)
    for i in range(35):
      box=Rect((10,10),(w, h))
      box.center=WIDTH/2, HEIGHT/2
      screen.draw.filled_rect(box, (r,g,b))
      w-=10
      h+=10
      r+=5
      g-=5
    

pgzrun.go()