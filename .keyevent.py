import pgzrun, random, pyautogui
print(pyautogui.size())
WIDTH,HEIGHT=pyautogui.size()
TITLE="Catch it!"
bee=Actor("bee.png")
bee.pos=(random.randint(0,800),random.randint(0,500))
flower=Actor("flower.png")
flower.pos=(random.randint(0,800),random.randint(0,500))
badflower=Actor("flower.png")
badflower.pos=(random.randint(0,800),random.randint(0,500))
score=0
message="Catch the flower"
gameover=False
def gameend():
    global gameover
    gameover=True 
def draw():
    global score
    screen.fill("blue")
    screen.blit("garden.png",(0,0))
    bee.draw()
    flower.draw()
    badflower.draw()
    screen.draw.text(message,(20,20),fontsize=30)
    screen.draw.text("score="+str(score),(20,50))
    screen.draw.text(f"score={score}",(20,70))
def update():
    global message,score
    if gameover:
        message="gameover"
    if not gameover:
        if keyboard.left:
            bee.x-=20
        if keyboard.up:
            bee.y-=20
        if keyboard.down:
            bee.y+=20
        if keyboard.right:
            bee.x+=20      
        if bee.colliderect(flower):
            score+=10
            message="You caught it!"
            flower.pos=(random.randint(0,800),random.randint(0,500))
            bee.pos=(random.randint(0,800),random.randint(0,500))
            badflower.pos=(random.randint(0,800),random.randint(0,500))
        if bee.colliderect(badflower):
            message="You caught the wrong one!"
            score-=10
            badflower.pos=(random.randint(0,800),random.randint(0,500))
            bee.pos=(random.randint(0,800),random.randint(0,500))
            flower.pos=(random.randint(0,800),random.randint(0,500))

clock.schedule(gameend,30.0)

pgzrun.go()