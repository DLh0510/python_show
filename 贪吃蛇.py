import pygame
import random

# 初始化 Pygame
pygame.init()

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
DARK_BLUE = (0, 0, 150)

# 窗口尺寸
GAME_WIDTH = 600
PANEL_WIDTH = 200
WINDOW_WIDTH = GAME_WIDTH + PANEL_WIDTH
WINDOW_HEIGHT = 600
BLOCK_SIZE = 20

# 创建窗口
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("贪吃蛇游戏")

# 游戏时钟
clock = pygame.time.Clock()

# 字体设置（使用系统默认字体）
font = pygame.font.SysFont("simhei", 24)  # 使用黑体
title_font = pygame.font.SysFont("simhei", 36, bold=True)

class Button:
    def __init__(self, x, y, width, height, text, color, active_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.active_color = active_color
        self.active = False

    def draw(self):
        current_color = self.active_color if self.active else self.color
        pygame.draw.rect(screen, current_color, self.rect)
        # 绘制边框
        pygame.draw.rect(screen, WHITE, self.rect, 2)
        text_surface = font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def check_click(self, pos):
        return self.rect.collidepoint(pos)

class Snake:
    def __init__(self):
        self.reset()
        
    def reset(self):
        self.body = [[GAME_WIDTH//2, WINDOW_HEIGHT//2]]
        self.direction = "RIGHT"
        self.new_direction = "RIGHT"
        self.grow = False
        
    def move(self):
        # 方向控制
        if (self.direction, self.new_direction) not in [("UP", "DOWN"), 
                                                       ("DOWN", "UP"),
                                                       ("LEFT", "RIGHT"),
                                                       ("RIGHT", "LEFT")]:
            self.direction = self.new_direction
            
        # 计算新头部位置
        head = self.body[0].copy()
        if self.direction == "RIGHT":
            head[0] += BLOCK_SIZE
        elif self.direction == "LEFT":
            head[0] -= BLOCK_SIZE
        elif self.direction == "UP":
            head[1] -= BLOCK_SIZE
        elif self.direction == "DOWN":
            head[1] += BLOCK_SIZE
            
        self.body.insert(0, head)
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
            
    def draw(self):
        for index, segment in enumerate(self.body):
            # 蛇头用不同颜色
            color = GREEN if index > 0 else (0, 200, 0)
            pygame.draw.rect(screen, color, 
                           (segment[0], segment[1], BLOCK_SIZE-1, BLOCK_SIZE-1))

class Food:
    def __init__(self):
        self.position = []
        self.randomize_position()
        
    def randomize_position(self):
        self.position = [
            random.randrange(0, GAME_WIDTH//BLOCK_SIZE) * BLOCK_SIZE,
            random.randrange(0, WINDOW_HEIGHT//BLOCK_SIZE) * BLOCK_SIZE
        ]
        
    def draw(self):
        pygame.draw.rect(screen, RED, 
                        (self.position[0], self.position[1], BLOCK_SIZE-1, BLOCK_SIZE-1))

def draw_panel(buttons, score):
    # 绘制右侧面板
    pygame.draw.rect(screen, DARK_BLUE, (GAME_WIDTH, 0, PANEL_WIDTH, WINDOW_HEIGHT))
    
    # 绘制标题
    title = title_font.render("速度设置", True, WHITE)
    screen.blit(title, (GAME_WIDTH + 20, 30))
    
    # 绘制按钮
    for button in buttons:
        button.draw()
    
    # 显示分数
    score_text = font.render(f"当前分数: {score}", True, WHITE)
    screen.blit(score_text, (GAME_WIDTH + 20, 450))

def game_loop():
    snake = Snake()
    food = Food()
    score = 0
    game_over = False
    speed_settings = {"man": 200, "zhong": 150, "kuai": 100}  # 速度字典
    
    # 创建速度按钮（使用拼音）
    speed_buttons = [
        Button(GAME_WIDTH + 50, 150, 100, 50, "慢速", BLUE, DARK_BLUE),
        Button(GAME_WIDTH + 50, 250, 100, 50, "中速", BLUE, DARK_BLUE),
        Button(GAME_WIDTH + 50, 350, 100, 50, "快速", BLUE, DARK_BLUE)
    ]
    current_speed = "zhong"  # 默认速度
    speed_buttons[1].active = True
    
    last_move_time = pygame.time.get_ticks()
    
    running = True
    while running:
        current_time = pygame.time.get_ticks()
        
        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if game_over:
                        snake.reset()
                        food.randomize_position()
                        score = 0
                        game_over = False
                elif not game_over:
                    if event.key in [pygame.K_UP, pygame.K_DOWN, 
                                    pygame.K_LEFT, pygame.K_RIGHT]:
                        new_dir = {
                            pygame.K_UP: "UP",
                            pygame.K_DOWN: "DOWN",
                            pygame.K_LEFT: "LEFT",
                            pygame.K_RIGHT: "RIGHT"
                        }[event.key]
                        snake.new_direction = new_dir
            elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                mouse_pos = pygame.mouse.get_pos()
                for index, button in enumerate(speed_buttons):
                    if button.check_click(mouse_pos):
                        # 更新按钮状态
                        for btn in speed_buttons:
                            btn.active = False
                        button.active = True
                        # 根据按钮索引设置速度
                        speed_keys = list(speed_settings.keys())
                        current_speed = speed_keys[index]
        
        if not game_over:
            # 定时移动
            if current_time - last_move_time >= speed_settings[current_speed]:
                snake.move()
                last_move_time = current_time
                
                # 碰撞检测
                head = snake.body[0]
                # 边界检测
                if (head[0] < 0 or head[0] >= GAME_WIDTH or
                    head[1] < 0 or head[1] >= WINDOW_HEIGHT):
                    game_over = True
                # 自碰检测
                for segment in snake.body[1:]:
                    if head == segment:
                        game_over = True
                
                # 吃食物检测
                if head == food.position:
                    snake.grow = True
                    food.randomize_position()
                    score += 1
        
        # 绘制界面
        screen.fill(BLACK)
        
        # 游戏区域边框
        pygame.draw.rect(screen, WHITE, (0, 0, GAME_WIDTH, WINDOW_HEIGHT), 2)
        
        snake.draw()
        food.draw()
        draw_panel(speed_buttons, score)
        
        # 游戏结束提示
        if game_over:
            game_over_text = title_font.render("游戏结束！", True, RED)
            restart_text = font.render("按空格键重新开始", True, WHITE)
            screen.blit(game_over_text, (GAME_WIDTH//2 - 100, WINDOW_HEIGHT//2 - 30))
            screen.blit(restart_text, (GAME_WIDTH//2 - 120, WINDOW_HEIGHT//2 + 30))
        
        pygame.display.update()
        clock.tick(60)  # 保持60FPS

    pygame.quit()

if __name__ == "__main__":
    game_loop()