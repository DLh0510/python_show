import pygame
import random

# 初始化游戏引擎
pygame.init()
WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("俄罗斯方块")
clock = pygame.time.Clock()

# 颜色配置
COLORS = [
    (0, 255, 255),   # 青色
    (255, 165, 0),    # 橙色
    (0, 0, 255),      # 蓝色
    (255, 255, 0),    # 黄色
    (0, 255, 0),      # 绿色
    (255, 0, 255),    # 紫色
    (255, 0, 0)       # 红色
]
BG_COLOR = (28, 28, 38)
BORDER_COLOR = (70, 70, 100)
GAME_OVER_COLOR = (255, 50, 50)

# 游戏参数
GRID_SIZE = 34
GRID_WIDTH = 10
GRID_HEIGHT = 20
GAME_LEFT = 80
GAME_TOP = 120

# 方块形状数据库
SHAPES = [
    [[1, 1, 1, 1]],           # I型
    [[1, 0, 0], [1, 1, 1]],   # L型
    [[0, 0, 1], [1, 1, 1]],   # J型
    [[1, 1], [1, 1]],         # O型
    [[0, 1, 1], [1, 1, 0]],   # S型
    [[0, 1, 0], [1, 1, 1]],   # T型
    [[1, 1, 0], [0, 1, 1]]    # Z型
]


class TetrisGame:
    def __init__(self):
        self.reset_game()

    def reset_game(self):
        """重置游戏状态"""
        self.grid = [[0]*GRID_WIDTH for _ in range(GRID_HEIGHT)]
        self.score = 0
        self.current_piece = self._new_piece()
        self.game_over = False
        self.paused = False

    def _new_piece(self):
        return {
            'shape': random.choice(SHAPES),
            'color': random.choice(COLORS),
            'x': GRID_WIDTH//2 - 2,
            'y': 0
        }

    def _check_collision(self, dx=0, dy=0):
        for y, row in enumerate(self.current_piece['shape']):
            for x, cell in enumerate(row):
                if cell:
                    new_x = self.current_piece['x'] + x + dx
                    new_y = self.current_piece['y'] + y + dy
                    if not (0 <= new_x < GRID_WIDTH):
                        return True
                    if new_y >= GRID_HEIGHT:
                        return True
                    if new_y >= 0 and self.grid[new_y][new_x]:
                        return True
        return False

    def rotate_piece(self):
        original_shape = self.current_piece['shape']
        rotated = [list(row[::-1]) for row in zip(*original_shape)]
        original_x = self.current_piece['x']

        self.current_piece['shape'] = rotated
        if self._check_collision():
            self.current_piece['shape'] = original_shape
        else:
            while self.current_piece['x'] + len(rotated[0]) > GRID_WIDTH:
                self.current_piece['x'] -= 1

    def _lock_piece(self):
        """锁定方块并检查游戏结束"""
        # 锁定当前方块
        for y, row in enumerate(self.current_piece['shape']):
            for x, cell in enumerate(row):
                if cell:
                    grid_y = self.current_piece['y'] + y
                    grid_x = self.current_piece['x'] + x
                    if grid_y < 0:  # 方块出现在可视区域上方
                        self.game_over = True
                        return
                    self.grid[grid_y][grid_x] = self.current_piece['color']

        # 生成新方块并检测碰撞
        self._clear_lines()
        self.current_piece = self._new_piece()
        if self._check_collision():
            self.game_over = True

    def _clear_lines(self):
        lines_cleared = 0
        new_grid = []
        for row in self.grid:
            if all(cell != 0 for cell in row):
                lines_cleared += 1
            else:
                new_grid.append(row)

        self.grid = [[0]*GRID_WIDTH for _ in range(lines_cleared)] + new_grid
        score_table = [0, 100, 300, 500, 800]
        self.score += score_table[lines_cleared] if lines_cleared < 5 else 800

    def _draw_game_border(self, surface):
        """绘制游戏边框"""
        # 外层边框
        outer_rect = (GAME_LEFT-8, GAME_TOP-8,
                      GRID_WIDTH*GRID_SIZE+16, GRID_HEIGHT*GRID_SIZE+16)
        pygame.draw.rect(surface, BORDER_COLOR, outer_rect, 5)

        # 内层边框
        inner_rect = (GAME_LEFT-2, GAME_TOP-2,
                      GRID_WIDTH*GRID_SIZE+4, GRID_HEIGHT*GRID_SIZE+4)
        pygame.draw.rect(surface, (120, 120, 150), inner_rect, 2)

    def _draw_control_panel(self, surface):
        """绘制右侧操作面板"""
        panel_x = GAME_LEFT + GRID_WIDTH*GRID_SIZE + 50
        panel_y = GAME_TOP + 40

        # 背景板
        pygame.draw.rect(surface, (45, 45, 65),
                         (panel_x-20, panel_y-20, 260, 240))

        # 操作说明
        font = pygame.font.SysFont("simhei", 24)
        controls = [
            "← → : 移动",
            "↑   : 旋转",
            "↓   : 加速",
            "空格: 速降",
            "P   : 暂停",
            "R   : 重玩"
        ]

        for i, text in enumerate(controls):
            text_surf = font.render(text, True, (200, 200, 220))
            surface.blit(text_surf, (panel_x, panel_y + i*40))

    def _draw_score(self, surface):
        font = pygame.font.SysFont("arial", 36, True)
        text = font.render(f"积分: {self.score}", True, (180, 200, 220))
        pygame.draw.rect(surface, (50, 60, 80), (GAME_LEFT-10, 40, 200, 50))
        surface.blit(text, (GAME_LEFT, 50))

    def draw_game_over(self, surface):
        """绘制游戏结束画面"""
        # 半透明遮罩
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        surface.blit(overlay, (0, 0))

        # 游戏结束文字
        font = pygame.font.SysFont("simhei", 72)
        text = font.render("游戏结束!", True, GAME_OVER_COLOR)
        text_rect = text.get_rect(center=(WIDTH//2, HEIGHT//2 - 50))
        surface.blit(text, text_rect)

        # 重启提示
        small_font = pygame.font.SysFont("simhei", 36)
        restart_text = small_font.render("按 R 键重新开始", True, (200, 200, 200))
        restart_rect = restart_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 50))
        surface.blit(restart_text, restart_rect)

    def draw(self, surface):
        surface.fill(BG_COLOR)
        self._draw_game_border(surface)

        # 绘制已锁定方块
        for y, row in enumerate(self.grid):
            for x, cell in enumerate(row):
                if cell:
                    rect = (GAME_LEFT + x*GRID_SIZE + 2,
                            GAME_TOP + y*GRID_SIZE + 2,
                            GRID_SIZE - 4, GRID_SIZE - 4)
                    pygame.draw.rect(surface, cell, rect)

        # 绘制当前方块
        if self.current_piece and not self.game_over:
            for y, row in enumerate(self.current_piece['shape']):
                for x, cell in enumerate(row):
                    if cell:
                        rect = (GAME_LEFT + (self.current_piece['x']+x)*GRID_SIZE + 2,
                                GAME_TOP +
                                (self.current_piece['y']+y)*GRID_SIZE + 2,
                                GRID_SIZE - 4, GRID_SIZE - 4)
                        pygame.draw.rect(
                            surface, self.current_piece['color'], rect)

        self._draw_score(surface)
        self._draw_control_panel(surface)

        # 绘制游戏结束画面
        if self.game_over:
            self.draw_game_over(surface)


def main():
    game = TetrisGame()
    fall_speed = 800  # 下落间隔(ms)
    last_fall = pygame.time.get_ticks()

    running = True
    while running:
        current_time = pygame.time.get_ticks()
        WIN.fill(BG_COLOR)

        # 事件处理
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:  # 重置游戏
                    game.reset_game()
                if game.game_over:
                    continue
                if event.key == pygame.K_LEFT:
                    if not game._check_collision(dx=-1):
                        game.current_piece['x'] -= 1
                elif event.key == pygame.K_RIGHT:
                    if not game._check_collision(dx=1):
                        game.current_piece['x'] += 1
                elif event.key == pygame.K_DOWN:
                    if not game._check_collision(dy=1):
                        game.current_piece['y'] += 1
                elif event.key == pygame.K_UP:
                    game.rotate_piece()
                elif event.key == pygame.K_SPACE:
                    while not game._check_collision(dy=1):
                        game.current_piece['y'] += 1
                    game._lock_piece()
                elif event.key == pygame.K_p:
                    game.paused = not game.paused

        # 游戏逻辑
        if not game.paused and not game.game_over:
            if current_time - last_fall > fall_speed:
                if not game._check_collision(dy=1):
                    game.current_piece['y'] += 1
                else:
                    game._lock_piece()
                last_fall = current_time

        # 绘制游戏
        game.draw(WIN)
        pygame.display.update()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
