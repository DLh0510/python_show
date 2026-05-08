import pygame
import subprocess
import sys
import os

pygame.init()

# 窗口设置
WIDTH, HEIGHT = 1000, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python 趣味小程序展示")
clock = pygame.time.Clock()

# 获取当前脚本所在目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 颜色
BG_COLOR = (30, 30, 46)
PANEL_COLOR = (40, 42, 60)
BTN_COLOR = (55, 60, 90)
BTN_HOVER = (75, 80, 120)
BTN_ACTIVE = (100, 110, 160)
TEXT_COLOR = (220, 220, 240)
ACCENT = (130, 170, 255)
TITLE_COLOR = (255, 255, 255)
DESC_COLOR = (180, 180, 200)
FOOTER_COLOR = (100, 100, 130)

# 字体（兼容 macOS / Windows）
def get_font(size, bold=False):
    # 直接加载字体文件，最可靠
    font_path = "/Users/hdl/Library/Fonts/SIMHEI.ttf"
    try:
        return pygame.font.Font(font_path, size)
    except:
        for name in ["simhei", "hiraginosansgb", "stheitimedium", "songti"]:
            f = pygame.font.SysFont(name, size, bold=bold)
            if f:
                return f
        return pygame.font.SysFont(None, size, bold=bold)

font = get_font(22)
font_bold = get_font(24, bold=True)
title_font = get_font(36, bold=True)
desc_font = get_font(20)
footer_font = get_font(18)

# 程序列表
programs = [
    {
        "name": "🐍 贪吃蛇",
        "file": "贪吃蛇.py",
        "desc": "经典贪吃蛇游戏\n\n操作：方向键控制移动\n右侧面板可调节速度\n\n技术：Pygame 游戏开发\n面向对象编程、碰撞检测",
    },
    {
        "name": "🧱 俄罗斯方块",
        "file": "俄罗斯方块（新）.py",
        "desc": "经典俄罗斯方块\n\n操作：←→移动 ↑旋转 ↓加速\n空格速降 P暂停 R重玩\n\n技术：Pygame、矩阵旋转算法\n碰撞检测、消行判定",
    },
    {
        "name": "❤️ 爱心烟花",
        "file": "爱心.py",
        "desc": "动态爱心粒子动画\n\n自动播放，无需操作\n\n技术：Turtle 图形库\n参数方程、粒子系统\nHSV 色彩空间转换",
    },
    {
        "name": "🎨 哆啦A梦",
        "file": "哆啦A梦.py",
        "desc": "Turtle 绘制哆啦A梦\n\n自动绘制，观看过程即可\n\n技术：Turtle 绑定绘图\n贝塞尔曲线、图形组合",
    },
    {
        "name": "✊ 石头剪刀布",
        "file": "石头剪刀布_GUI.py",
        "desc": "经典猜拳小游戏\n\n鼠标点击选择出拳\n自动计分，可重置\n\n技术：Pygame 图形界面\n随机数、条件判断",
    },
]

# 按钮区域
LEFT_W = 280
BTN_H = 70
BTN_MARGIN = 12
BTN_START_Y = 120

selected = -1
hovered = -1
running_process = None


def draw_button(index, rect):
    global hovered
    color = BTN_ACTIVE if index == selected else (BTN_HOVER if index == hovered else BTN_COLOR)
    pygame.draw.rect(screen, color, rect, border_radius=10)
    if index == selected:
        pygame.draw.rect(screen, ACCENT, rect, 2, border_radius=10)
    text = font_bold.render(programs[index]["name"], True, TEXT_COLOR)
    screen.blit(text, (rect.x + 20, rect.y + (BTN_H - text.get_height()) // 2))


def draw_desc(index):
    """右侧描述区域"""
    panel_x = LEFT_W + 30
    panel_y = BTN_START_Y
    panel_w = WIDTH - LEFT_W - 60
    panel_h = HEIGHT - BTN_START_Y - 80

    pygame.draw.rect(screen, PANEL_COLOR, (panel_x, panel_y, panel_w, panel_h), border_radius=12)

    if index < 0:
        hint = desc_font.render("← 点击左侧按钮启动程序", True, FOOTER_COLOR)
        screen.blit(hint, (panel_x + 40, panel_y + panel_h // 2 - 10))
        return

    prog = programs[index]
    # 标题
    t = title_font.render(prog["name"], True, ACCENT)
    screen.blit(t, (panel_x + 30, panel_y + 25))

    # 描述文字（多行）
    lines = prog["desc"].split("\n")
    y = panel_y + 80
    for line in lines:
        s = desc_font.render(line, True, DESC_COLOR)
        screen.blit(s, (panel_x + 30, y))
        y += 30

    # 启动提示
    tip = font.render("🚀 点击按钮即可启动运行", True, ACCENT)
    screen.blit(tip, (panel_x + 30, panel_y + panel_h - 50))


def launch_program(index):
    """启动对应程序"""
    filepath = os.path.join(BASE_DIR, programs[index]["file"])
    if os.path.exists(filepath):
        subprocess.Popen([sys.executable, filepath], cwd=BASE_DIR)


# 主循环
running = True
while running:
    mouse_pos = pygame.mouse.get_pos()
    hovered = -1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for i in range(len(programs)):
                rect = pygame.Rect(20, BTN_START_Y + i * (BTN_H + BTN_MARGIN), LEFT_W - 40, BTN_H)
                if rect.collidepoint(mouse_pos):
                    selected = i
                    launch_program(i)

    # 绘制
    screen.fill(BG_COLOR)

    # 标题
    t = title_font.render("Python 趣味小程序展示", True, TITLE_COLOR)
    screen.blit(t, (WIDTH // 2 - t.get_width() // 2, 30))

    # 左侧分割线
    pygame.draw.line(screen, (60, 60, 80), (LEFT_W, BTN_START_Y - 10), (LEFT_W, HEIGHT - 70), 2)

    # 按钮
    for i in range(len(programs)):
        rect = pygame.Rect(20, BTN_START_Y + i * (BTN_H + BTN_MARGIN), LEFT_W - 40, BTN_H)
        if rect.collidepoint(mouse_pos):
            hovered = i
        draw_button(i, rect)

    # 右侧描述
    draw_desc(selected if selected >= 0 else hovered)

    # 底部
    footer = footer_font.render("河南经济贸易技师学院 · 信息技术产业学院 · 技能展示周", True, FOOTER_COLOR)
    screen.blit(footer, (WIDTH // 2 - footer.get_width() // 2, HEIGHT - 40))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
