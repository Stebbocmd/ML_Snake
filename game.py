import pygame
import random
pygame.init()
CELL = 20

class Q_Learning_Snake:
    def __init__(self,width = 800, height = 600):
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 22, bold=True)
        self.reset()

    def reset(self):
        self.dx = CELL
        self.dy = 0
        center_x = (self.width // CELL // 2) * CELL
        center_y = (self.height // CELL // 2) * CELL
        self.head_x = center_x
        self.head_y = center_y
        self.snake = [                   
                        (self.head_x,self.head_y),
                        (center_x - CELL,center_y),
                        (center_x - 2*CELL,center_y)
                    ]
        self.score = 0
        self.frame_iteration = 0
        self.food = None
        self._place_food()

    def _place_food(self):
        self.food_x = random.randint(0,(self.width // CELL) -1) * CELL
        self.food_y = random.randint(0,(self.height // CELL) -1) * CELL
        self.food = (self.food_x,self.food_y)
        if self.food in self.snake:
            self._place_food()
            

    def is_collision(self,point = None):
        if point is None:
            point = (self.head_x,self.head_y)
        x , y = point
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return True
        if point in self.snake[1:]:
            return True
        return False

    def move(self,action):
        directions = [(CELL,0),(0,CELL),(-CELL,0),(0,-CELL)]
        idx = directions.index((self.dx,self.dy))
        if action == [1,0,0]: new_idx = idx
        elif action == [0,1,0]: new_idx = (idx+1) % 4
        else: new_idx = (idx-1) % 4
        self.dx,self.dy = directions[new_idx]
        self.head_x = self.head_x + self.dx
        self.head_y = self.head_y + self.dy
        self.snake.insert(0,(self.head_x,self.head_y))

    def update_ui(self):
        self.screen.fill((18, 18, 28))
        for gx in range(0, self.width, CELL):
            pygame.draw.line(self.screen, (28, 28, 42), (gx, 0), (gx, self.height))
        for gy in range(0, self.height, CELL):
            pygame.draw.line(self.screen, (28, 28, 42), (0, gy), (self.width, gy))

        for i, (x, y) in enumerate(self.snake):
            color = (80, 220, 100) if i == 0 else (45, 175, 75)
            pygame.draw.rect(self.screen, color, (x+1,y+1,CELL - 2,CELL - 2),border_radius=5)

        pygame.draw.rect(self.screen,(235, 65, 65),(self.food[0] + 2,self.food[1] + 2,CELL - 4,CELL - 4),border_radius=8)
        score_surf = self.font.render(f"Score: {self.score}", True, (230, 230, 240))
        self.screen.blit(score_surf, (12, 10))
        pygame.display.update()
        self.clock.tick(120)

    def play_step(self,action):

        self.frame_iteration = self.frame_iteration + 1
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        self.move(action)
        reward = 0
        game_over = False

        if (self.head_x, self.head_y) == self.food:
            self.score = self.score + 1
            reward = 10
            self._place_food()
        else: self.snake.pop()

        if self.is_collision() or self.frame_iteration > 100 * len(self.snake):
            game_over = True
            reward = -10
            return reward, game_over, self.score
        
        self.update_ui()
        return reward, game_over, self.score

if __name__ == "__main__":
    game = Q_Learning_Snake()
    while(True):
        action = random.choice([[1,0,0],[0,1,0],[0,0,1]])
        reward,game_over,score = game.play_step(action)
        if game_over:
            print("Score: ", score)
            game.reset()