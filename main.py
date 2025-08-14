#imports
import pygame
import random
from cube import Cube
from wall import Wall
from brearcutter import Knife
from CWall import CW

#values
WIDTH = 1100
HEIGHT = 800

RED    = (255, 0,   0)
BLUE   = (0,   0, 255)
GREEN  = (0, 255,   0)
YELLOW = (255,255,  0)
WHITE  = (255,255,255)
BLACK  = (0,   0,   0)
WALL_C = (150, 50,  50)
YELLOW1 = (250,250,0)

#main function
def main():
    
    #inicialisation
    pygame.init()
    def play_bounce():
    	sound = pygame.mixer.Sound("bounce.mp3")
    	sound.set_volume(0.3)               
    	sound.play()                       
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
   
    
    #who is win
    winner = None
    
    #cubes speed
    sp = [3, -3]
    
    #cubes positions
    pos = [[110,689], [110,730], [60,740], [60,689]]
    p1 = random.choice(pos)
    pos.remove(p1)
    p2 = random.choice(pos)
    pos.remove(p2)
    p3 = random.choice(pos)
    pos.remove(p3)
    p4 = random.choice(pos)
    pos.remove(p4)
    
    # Cubes
    red = Cube(p1[0], p1[1], 50,  random.choice(sp),  random.choice(sp), RED)
    blue = Cube(p2[0], p2[1], 50, random.choice(sp),  random.choice(sp), BLUE)
    green = Cube(p3[0], p3[1], 50,  random.choice(sp), random.choice(sp), GREEN)
    yellow = Cube(p4[0], p4[1], 50,  random.choice(sp), random.choice(sp), YELLOW)
    
    #list of cubes
    cubes = [
        red,
        blue,
        green,
        yellow
    ]
    
    # breadcutter
    knife = Knife(700, 350)
    
    
    #Moving wall 1
    moving_wall = Wall(-1100, 650, 1000, 150,YELLOW1)
    # moving num
    mxo = float(moving_wall.rect.x)
    
    #second moving wall
    s_moving_wall = Wall(1000,800,100,800, YELLOW1)
    #moving num 2
    mxs = float(s_moving_wall.rect.y)
    
    #third moving wall
    t_moving_wall = Wall(1100, 0, 950,200, YELLOW1)
    # moving num 3
    mxt = float(t_moving_wall.rect.x)
    
    #fourth moving wall
    f_moving_wall = Wall(200, -600, 300, 600, YELLOW1)
    #moving num 4
    myf = float(f_moving_wall.rect.y)
    
    fi_moving_wall = Wall(200, -600, 1000, 600, YELLOW1)
    myfi = float(fi_moving_wall.rect.y)
    
    si_moving_wall = Wall(1100, 600, 900, 50, YELLOW1)
    mxsi = float(si_moving_wall.rect.x)
    
    se_moving_wall = Wall(100, 800, 100, 800, YELLOW1)
    myse = float(se_moving_wall.rect.y)
    
    
    #walls` speed
    speed = 1.5

    # list of walls
    walls = [
    	moving_wall,
        s_moving_wall,
        t_moving_wall,
        f_moving_wall,
        fi_moving_wall,
        si_moving_wall,
        se_moving_wall,
        Wall(0,   100,   100, 550, WALL_C),
        Wall(0, 650, 1000,  50,  WALL_C),
        Wall(950,200, 50, 500, WALL_C),
        Wall(500,200, 500, 50, WALL_C),
        Wall(500,200, 50, 300, WALL_C),
        Wall(110,0, 90, 600, WALL_C),
        Wall(350,200, 150, 50, WALL_C),
        Wall(200,350, 200, 50, WALL_C),
        Wall(350,450, 150, 50, WALL_C)
    ]
    
    cwalls = [
        CW(1000,670,100,30, RED),
        CW(1000,640,100,30, GREEN),
        CW(1000,610,100,30, YELLOW),
        CW(1000,580,100,30, BLUE),
    

        CW(1000,520,100,30, GREEN),
        CW(1000,490,100,30, YELLOW),
        CW(1000,460,100,30, BLUE),
        CW(1000,430,100,30, RED),
        #CW(1050,400,50,30, GREEN),
        CW(1000,370,100,30, YELLOW),
        CW(1000,340,100,30, BLUE),
        CW(1000,310,100,30, RED),
        CW(1000,280,100,30, GREEN),
        
        #CW(1050,370,50,30,
        #CW(1050,220,50,30, BLUE)
    ]
    
    #flags for movinf walls
    SW = False
    TW = False
    FW = False
    FIW = False
    SIW = False
    SEW = False
    
    
    running = True
    
    #main loop
    while running:
        #exit inicialisation
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                running = False
                

        # move 1 wall
        if mxo < 0:
        	mxo += speed
        	moving_wall.rect.x = int(mxo)
        else:
        	# start second wall move
        	SW = True
        	
        #move second wall
        if SW and mxs > 0:
        	mxs -= 1
        	s_moving_wall.rect.y = int(mxs)
        elif SW:
        	#activate third wall
        	TW = True
        	
        #third wall moves
        if TW and mxt > 250:
        	mxt -= speed
        	t_moving_wall.rect.x = int(mxt)
        elif TW == True:
        	#activate fourth wall
        	FW = True
        	
        #move fourth wall
        if FW == True and myf <-100:
        	myf += speed
        	f_moving_wall.rect.y = int(myf)
        elif FW== True:
        	FIW = True
        if FIW == True and myfi< 0:
        	myfi += speed
        	fi_moving_wall.rect.y = int(myfi)
        elif FIW == True:
        	SIW = True
        if SIW == True and mxsi > 100:
        	mxsi -= speed
        	si_moving_wall.rect.x = int(mxsi)
        elif SIW == True:
        	SEW = True
        if SEW == True and myse >0:
        	myse -= speed
        	se_moving_wall.rect.y = int(myse)
        	
        #screen color
        screen.fill(WHITE)
        
        
        #update knife position
        knife.update_position()   
        
        #draw the knife
        knife.draw(screen)
        
        #cubes inicialization
        for cube in cubes:
            cube.move()
        
        for cube in cubes:
            for cwall in cwalls:
                cwall.crush(cube)
        cwalls = [w for w in cwalls if not w.broken]
        
        for cube in cubes:
            cube.bounce_screen(WIDTH, HEIGHT, play_bounce)
            cube.bounce_walls_custom(walls, play_bounce)
            cube.bounce_walls_custom(cwalls, play_bounce)
            cube.check_bounds(WIDTH,HEIGHT)
          
           
            
        #finding winner
        if winner is None:
            if red.rect.x < 100 and red.rect.y < 100:
                winner = "Red wins!"
                color = RED
            elif blue.rect.x < 100 and blue.rect.y < 100:
                winner = "Blue wins!"
                color = BLUE
            elif green.rect.x < 100 and green.rect.y < 100:
                winner = "Green wins!"
                color = GREEN
            elif yellow.rect.x < 100 and yellow.rect.y < 100:
                winner = "Yellow wins!"
                color = YELLOW
                
        # Try pick knife
        for cube in cubes:
        	if cube.alive:
        		cube.try_pick_knife(knife)
        #try to attack
        for i in range(len(cubes)):
            for j in range(len(cubes)):
            	if i != j and cubes[i].alive and cubes[j].alive:
            		cubes[i].check_attack(cubes[j], knife)
            		
        # bounces cubes
        for i in range(len(cubes)):
            for j in range(i+1, len(cubes)):
                cubes[i].bounce_with_cube(cubes[j])
                
                
                
        #finish
        pygame.draw.rect(screen, GREEN, (0,0,100,100))
        
        #finish border
        pygame.draw.rect(screen, BLACK, (0,0,100,100), 5)

        # screen border
        pygame.draw.rect(screen, BLACK, (0,0,WIDTH,HEIGHT), 5)
        
        # walls draw
        for wall in walls:
            wall.draw(screen, BLACK)
            
        for cwall in cwalls:
        	cwall.draw(screen)
        	
        #cubes draw
        for cube in cubes:
            cube.draw(screen, BLACK)
            
        #find winner and print some text
        if winner is not None:
            pygame.draw.rect(screen, BLACK, (550,400, 500,90))
            font = pygame.font.Font(None, 100)
            text_surf = font.render(winner, True, color)
            screen.blit(text_surf, (550,400))
            
        #screen update
        pygame.display.flip()
        
        #fps
        clock.tick(60)
	
    #exit
    pygame.quit()

#start the programm
if __name__ == "__main__":
    main()