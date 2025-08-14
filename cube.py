import pygame


#Cube class
class Cube:
    def __init__(self, x, y, size, vx, vy, color):
        # x, y       — координаты
        # size       — размер стороны квадрата
        # vx, vy     — скорости по X и Y
        # color      — цвет куба
        self.rect = pygame.Rect(x, y, size, size)
        self.size = size
        self.vx = vx
        self.vy = vy
        self.color = color
        self.kill = pygame.mixer.Sound("kill.mp3")
        # флаг: держит ли куб нож
        self.has_knife = False
        # флаг: жив ли куб
        self.alive = True

    #moving function
    def move(self):
        if self.alive:
            self.rect.x += self.vx
            self.rect.y += self.vy

    #screen bounce function
    # добавлен параметр sound_fn — функция для проигрывания звука
    def bounce_screen(self, width, height, sound_fn=None):
        if not self.alive:
            return
        if self.rect.left > width or self.rect.right < 0 or self.rect.top > height or self.rect.bottom < 0:
        	self.alive = False
        	self.vx = self.vy = 0
        	return
        bounced = False

        if self.rect.left < 0:
            self.rect.left = 0
            self.vx = -self.vx
            bounced = True
        elif self.rect.right > width:
            self.rect.right = width
            self.vx = -self.vx
            bounced = True

        if self.rect.top < 0:
            self.rect.top = 0
            self.vy = -self.vy
            bounced = True
        elif self.rect.bottom > height:
            self.rect.bottom = height
            self.vy = -self.vy
            bounced = True
        

        if bounced and sound_fn:
            sound_fn()

    #bounce with walls function
    def bounce_walls_custom(self, walls, sound_fn=None):
        if not self.alive:
            return

        for wall in walls:
            if self.rect.colliderect(wall.rect):
                dx_left   = wall.rect.right  - self.rect.left
                dx_right  = self.rect.right   - wall.rect.left
                dy_top    = wall.rect.bottom - self.rect.top
                dy_bottom = self.rect.bottom  - wall.rect.top

                move_x = dx_left if abs(dx_left) < abs(dx_right) else -dx_right
                move_y = dy_top  if abs(dy_top)  < abs(dy_bottom) else -dy_bottom

                if abs(move_x) < abs(move_y):
                    self.rect.x += move_x
                    self.vx = -self.vx
                else:
                    self.rect.y += move_y
                    self.vy = -self.vy

                if sound_fn:
                    sound_fn()

    #cubes bounce function
    def bounce_with_cube(self, other, sound_fn=None):
        if not (self.alive and other.alive):
            return

        if self.rect.colliderect(other.rect):
            dx_left   = other.rect.right  - self.rect.left
            dx_right  = self.rect.right   - other.rect.left
            dy_top    = other.rect.bottom - self.rect.top
            dy_bottom = self.rect.bottom  - other.rect.top

            move_x = dx_left if abs(dx_left) < abs(dx_right) else -dx_right
            move_y = dy_top  if abs(dy_top)  < abs(dy_bottom) else -dy_bottom

            if abs(move_x) < abs(move_y):
                shift = move_x // 2
                self.rect.x   += shift
                other.rect.x  -= shift
                self.vx, other.vx = -self.vx, -other.vx
            else:
                shift = move_y // 2
                self.rect.y   += shift
                other.rect.y  -= shift
                self.vy, other.vy = -self.vy, -other.vy

            if sound_fn:
                sound_fn()

    #have knife function
    def try_pick_knife(self, knife):
        if self.alive and not self.has_knife and not knife.picked_up:
            if self.rect.colliderect(knife.rect):
                knife.picked_up = True
                knife.holder = self
                self.has_knife = True

    #attack function
    def check_attack(self, other, knife):
        if self.alive and self.has_knife and other.alive:
            if self.rect.colliderect(other.rect):
                other.alive = False
                other.vx = other.vy = 0
                knife.drop_away(self, distance=80)
                self.has_knife = False
                self.kill.play()
                

    #cube draw
    def draw(self, surface, border_color):
        fill = self.color if self.alive else (100, 100, 100)
        pygame.draw.rect(surface, fill, self.rect)
        pygame.draw.rect(surface, border_color, self.rect, 5)

        eye_color = (255, 255, 255) if self.alive else (50, 50, 50)
        pygame.draw.rect(surface, eye_color, (self.rect.x + 8, self.rect.y + 10, 15, 30))
        pygame.draw.rect(surface, eye_color, (self.rect.x + 28, self.rect.y + 10, 15, 30))

        if self.vx > 0 and self.vy < 0:
            pygame.draw.rect(surface, (0,0,0), (self.rect.x +13, self.rect.y +11, 10,20))
            pygame.draw.rect(surface, (0,0,0), (self.rect.x +35, self.rect.y +11, 10,20))
        if self.vx > 0 and self.vy > 0:
            pygame.draw.rect(surface, (0,0,0), (self.rect.x +13, self.rect.y +22, 10,20))
            pygame.draw.rect(surface, (0,0,0), (self.rect.x +35, self.rect.y +22, 10,20))
        if self.vx < 0 and self.vy > 0:
            pygame.draw.rect(surface, (0,0,0), (self.rect.x +6,  self.rect.y +22, 10,20))
            pygame.draw.rect(surface, (0,0,0), (self.rect.x +28, self.rect.y +22, 10,20))
        if self.vx < 0 and self.vy < 0:
            pygame.draw.rect(surface, (0,0,0), (self.rect.x +6,  self.rect.y +11, 10,20))
            pygame.draw.rect(surface, (0,0,0), (self.rect.x +28, self.rect.y +11, 10,20))
    def check_bounds(self, width, height):
       if self.rect.left > width or self.rect.right < 0 or self.rect.top > height or self.rect.bottom < 0:
        self.alive = False
        self.vx = self.vy = 0