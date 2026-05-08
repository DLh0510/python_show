import pygame
import random

pygame.init()

WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("石头剪刀布")
clock = pygame.time.Clock()

# 字体
font_path = "/Users/hdl/Library/Fonts/SIMHEI.ttf"
try:
    font = pygame.font.Font(font_path, 28)
    font_big = pygame.font.Font(font_path, 48)
    font_small = pygame.font.Font(font_path, 22)
except:
    font = pygame.font.SysFont("simhei", 28)
    font_big = pygame.font.SysFont("simhei", 48)
    font_small = pygame.font.SysFont("simhei", 22)

# 颜色
BG = (30, 30, 46)
BTN_COLOR = (55, 60, 90)
BTN_HOVER = (80, 90, 130)
WIN_COLOR = (80, 200, 120)
LOSE_COLOR = (220, 80, 80)
DRAW_COLOR = (200, 200, 100)
WHITE = (220, 220, 240)
GRAY = (140, 140, 160)

choices = ["石头", "剪刀", "布"]
emojis = ["✊", "✌️", "🖐️"]

# 状态
player_score = 0
computer_score = 0
draw_count = 0
result_text = ""
result_color = WHITE
player_choice = ""
computer_choice = ""


def judge(player, computer):
    if player == computer:
        return "平局！", DRAW_COLOR
    wins = {"石头": "剪刀", "剪刀": "布", "布": "石头"}
    if wins[player] == computer:
        return "你赢了！", WIN_COLOR
    return "电脑赢了！", LOSE_COLOR


# 按钮
btn_w, btn_h = 150, 80
btn_y = 300
btn_gap = 30
total_w = btn_w * 3 + btn_gap * 2
start_x = (WIDTH - total_w) // 2
buttons = []
for i in range(3):
    x = start_x + i * (btn_w + btn_gap)
    buttons.append(pygame.Rect(x, btn_y, btn_w, btn_h))

# 重置按钮
reset_btn = pygame.Rect(WIDTH // 2 - 60, 430, 120, 40)

running = True
while running:
    mouse = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i, btn in enumerate(buttons):
                if btn.collidepoint(mouse):
                    player_choice = choices[i]
                    computer_choice = random.choice(choices)
                    result_text, result_color = judge(player_choice, computer_choice)
                    if "你赢" in result_text:
                        player_score += 1
                    elif "电脑" in result_text:
                        computer_score += 1
                    else:
                        draw_count += 1
            if reset_btn.collidepoint(mouse):
                player_score = computer_score = draw_count = 0
                result_text = ""
                player_choice = computer_choice = ""

    # 绘制
    screen.fill(BG)

    # 标题
    t = font_big.render("石头剪刀布", True, WHITE)
    screen.blit(t, (WIDTH // 2 - t.get_width() // 2, 20))

    # 比分
    score = font.render(f"你 {player_score}  :  {computer_score} 电脑  (平局 {draw_count})", True, GRAY)
    screen.blit(score, (WIDTH // 2 - score.get_width() // 2, 85))

    # 对战显示
    if player_choice:
        pi = choices.index(player_choice)
        ci = choices.index(computer_choice)
        vs_text = font_big.render(f"{emojis[pi]}  VS  {emojis[ci]}", True, WHITE)
        screen.blit(vs_text, (WIDTH // 2 - vs_text.get_width() // 2, 140))

        r = font.render(result_text, True, result_color)
        screen.blit(r, (WIDTH // 2 - r.get_width() // 2, 220))

        detail = font_small.render(f"你出了{player_choice}，电脑出了{computer_choice}", True, GRAY)
        screen.blit(detail, (WIDTH // 2 - detail.get_width() // 2, 260))

    # 选择按钮
    for i, btn in enumerate(buttons):
        color = BTN_HOVER if btn.collidepoint(mouse) else BTN_COLOR
        pygame.draw.rect(screen, color, btn, border_radius=12)
        pygame.draw.rect(screen, GRAY, btn, 2, border_radius=12)
        label = font.render(f"{emojis[i]} {choices[i]}", True, WHITE)
        screen.blit(label, (btn.x + (btn_w - label.get_width()) // 2, btn.y + (btn_h - label.get_height()) // 2))

    # 重置按钮
    rc = BTN_HOVER if reset_btn.collidepoint(mouse) else BTN_COLOR
    pygame.draw.rect(screen, rc, reset_btn, border_radius=8)
    rt = font_small.render("重置比分", True, WHITE)
    screen.blit(rt, (reset_btn.x + (120 - rt.get_width()) // 2, reset_btn.y + 8))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
