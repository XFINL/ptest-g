"""
预览脚本 - 运行游戏并截图
"""
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina(
    title='3D Game Preview',
    borderless=False,
    development_mode=False,
    size=(1280, 720),
)

# 创建地面
ground = Entity(
    model='plane',
    texture='grass',
    scale=(100, 1, 100),
    color=color.green.tint(-0.2),
    collider='box',
    texture_scale=(50, 50),
)

# 创建天空
sky = Sky(color=color.rgb(135, 206, 235))

# 光照
AmbientLight(color=color.rgba(100, 100, 100, 255))
DirectionalLight(color=color.rgba(255, 255, 200, 200), direction=(1, -2, -1))

# 场景装饰
for i in range(20):
    x = random.uniform(-40, 40)
    z = random.uniform(-40, 40)
    Entity(
        model='cube',
        scale=(0.3, random.uniform(0.3, 1.0), 0.3),
        position=(x, 0.15, z),
        color=color.green.tint(random.uniform(-0.3, 0.1)),
        collider='box',
    )

# 第一人称控制器
player = FirstPersonController(position=(0, 2, 0), speed=8)

# 提示文字
Text(
    text='WASD 移动 | 鼠标查看 | ESC 退出',
    position=(-0.85, 0.45),
    scale=1.5,
    color=color.white,
)

# 截图逻辑
screenshot_taken = False
frame_count = 0


def update():
    global screenshot_taken, frame_count
    frame_count += 1
    if frame_count == 5 and not screenshot_taken:
        screenshot_taken = True
        camera.position = (5, 3, 5)
        camera.look_at(Vec3(0, 0, 0))
        application.screenshot('screenshot.png')
        print('截图已保存: screenshot.png')
        invoke(app.quit, delay=1)


def input(key):
    if key == 'escape':
        app.quit()


app.run()