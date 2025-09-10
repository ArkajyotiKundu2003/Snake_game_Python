#Build the classic snake game using Pygame.
#Provide the report in PDF format and explain the project overview,
#duration taken to complete the project, outcome, challenges faced and
#conclusion of the project

import pygame
import random
import sys
pygame.init()
WIDTH, HEIGHT = 800, 600
GRID_SIZE = 20
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = HEIGHT // GRID_SIZE
FPS = 10



BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)  
DARK_GREEN = (0, 128, 0)
GREY = (40 , 40 , 40)



UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.length = 3
        self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.score = 0
        self.grow_to = 3

    def get_head_position(self):
        return self.positions[0]

    def turn(self, point):
        if self.length > 1 and (point[0] * -1, point[1] * -1) == self.direction:
            return
        else:
            self.direction = point

    def move(self):
        head = self.get_head_position()
        x, y = self.direction
        new_x = (head[0] + x) % GRID_WIDTH
        new_y = (head[1] + y) % GRID_HEIGHT
        new_position = (new_x, new_y)
        if new_position in self.positions[1:]:
            self.reset()
            return False
        self.positions.insert(0, new_position)
        if len(self.positions) > self.grow_to:
            self.positions.pop()
        return True
    def draw(self, surface):
        for i, p in enumerate(self.positions):
            rect = pygame.Rect(p[0] * GRID_SIZE, p[1] * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            if i == 0:
                pygame.draw.rect(surface, DARK_GREEN, rect)
                pygame.draw.rect(surface, BLACK, rect, 1)
            else:
                pygame.draw.rect(surface, GREEN, rect)
                pygame.draw.rect(surface, BLACK, rect, 1)
    def grow(self):
        self.grow_to += 1
        self.score += 10



class Food:
    def __init__(self):
        self.position = 0, 0 
        self.randomize_position()

    def randomize_position(self):
        self.position = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))

    def draw(self, surface):
        rect = pygame.Rect(self.position[0] * GRID_SIZE, self.position[1] * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(surface, RED, rect)
        pygame.draw.rect(surface, BLACK, rect, 1)


def draw_grid(surface):
    for y in range(0, HEIGHT, GRID_SIZE):
        for x in range(0, WIDTH, GRID_SIZE):
            rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(surface, GREY, rect, 1)


def main():
    clock = pygame.time.Clock()
    pygame.display.set_caption('Snake game by AJK')
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    snake = Snake()
    food = Food()
    font = pygame.font.Font(None , 20)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.turn(UP)
                elif event.key == pygame.K_DOWN:
                    snake.turn(DOWN)
                elif event.key == pygame.K_LEFT:
                    snake.turn(LEFT)
                elif event.key == pygame.K_RIGHT:
                    snake.turn(RIGHT)
        if not snake.move():
            food.randomize_position()
        if snake.get_head_position() == food.position:
            snake.grow()
            food.randomize_position()
            
            while food.position in snake.positions:
                    food.randomize_position()
        screen.fill(BLACK)
        draw_grid(screen)
        snake.draw(screen)
        food.draw(screen)
        score_text = font.render(f"Score: {snake.score}", True, WHITE)
        screen.blit(score_text, (5, 5))

        instructions = font.render('press R to restart and ESC to quit',True, WHITE)

        screen.blit(instructions, (WIDTH-instructions.get_width()-5, 5))
        pygame.display.update()
        clock.tick(FPS)
    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()

        











                


        

      

    
    





                


        

      

    
    
        


