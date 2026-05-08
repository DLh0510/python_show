import turtle
import math
import random
import colorsys

win = turtle.Screen()
win.bgcolor('black')
win.title('爱心烟花')
win.tracer(0)

heart = turtle.Turtle()
heart.hideturtle()

particles = []

def heart_curve(t):
    x = 16 * (math.sin(t) ** 3)
    y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
    return x * 2, y * 2

class Particle(turtle.Turtle):
    def __init__(self, burst=False):
        super().__init__(shape='circle')
        self.shapesize(random.uniform(0.2, 0.5))
        self.penup()
        self.alpha = 1.0
        self.fade = random.uniform(0.002, 0.005)
        
        # 统一初始化基础速度
        angle = random.uniform(0, 360)
        if burst:
            speed = random.uniform(15, 25)
            base_dy = math.sin(math.radians(angle)) * speed
            self.dy = base_dy + 2  # 先计算基础值再增加
        else:
            speed = random.uniform(1, 10)
            self.dy = math.sin(math.radians(angle)) * speed - 0.1
        
        # 公共的dx计算
        self.dx = math.cos(math.radians(angle)) * speed
        
        # 颜色设置
        hue = random.uniform(0.9, 1.1) % 1.0
        r, g, b = colorsys.hsv_to_rgb(hue, 0.8, 1.0)
        self.color(r, g, b)

    def update(self):
        self.alpha -= self.fade
        self.shapesize(max(0.1, self.alpha * 0.3))
        self.goto(self.xcor() + self.dx, self.ycor() + self.dy)
        self.dy -= 0.15

def animate(frame):
    global particles
    heart.clear()
    
    # 动态缩放（修复后的呼吸效果）
    scale = (math.sin(frame/30) + 1) * 3 + 1  # 减小缩放幅度
    
    # 彩虹色爱心
    hue = (frame % 100)/100
    r, g, b = colorsys.hsv_to_rgb(hue, 0.8, 1.0)
    heart.fillcolor(r, g, b)
    
    # 绘制爱心
    points = []
    for t in range(0, 360, 2):
        x, y = heart_curve(math.radians(t))
        points.append((x*scale, y*scale))
    
    heart.begin_fill()
    for x, y in points:
        heart.goto(x, y)
    heart.end_fill()
    
    # 粒子生成逻辑
    if frame % 3 == 0:
        for _ in range(3):
            particles.append(Particle())
    
    if frame % 50 == 0:
        for _ in range(30):  # 减少爆发粒子数量
            particles.append(Particle(burst=True))
    
    # 更新粒子
    for p in particles:
        p.update()
    
    particles = [p for p in particles if p.alpha > 0.1]
    
    win.update()
    win.ontimer(lambda: animate((frame + 1) % 200), 30)

animate(0)
turtle.done()