"""
3D Game - 使用 Ursina 引擎
地面和天空
"""

from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController


def create_ground():
    """创建地面"""
    ground = Entity(
        model='plane',
        texture='grass',
        scale=(100, 1, 100),
        color=color.green.tint(-0.2),
        collider='box',
        texture_scale=(50, 50),
    )
    return ground


def create_sky():
    """创建天空"""
    sky = Sky(
        color=color.rgb(135, 206, 235),  # 天蓝色
    )
    return sky


def setup_lighting():
    """设置光照"""
    # 环境光
    AmbientLight(color=color.rgba(100, 100, 100, 255))
    # 平行光（模拟太阳）
    DirectionalLight(
        color=color.rgba(255, 255, 200, 200),
        direction=(1, -2, -1),
    )


def create_scene_decoration():
    """添加一些场景装饰"""
    # 添加一些随机的小草块/石头来丰富场景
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


class Game(Ursina):
    def __init__(self):
        super().__init__(
            title='3D Game',
            borderless=False,
            development_mode=False,
        )

        # 创建地面
        self.ground = create_ground()

        # 创建天空
        self.sky = create_sky()

        # 设置光照
        setup_lighting()

        # 场景装饰
        create_scene_decoration()

        # 玩家第一人称控制
        self.player = FirstPersonController(
            position=(0, 2, 0),
            speed=8,
        )

        # 显示提示文字
        Text(
            text='WASD 移动 | 鼠标查看 | ESC 退出',
            position=(-0.85, 0.45),
            scale=1.5,
            color=color.white,
        )


if __name__ == '__main__':
    game = Game()
    game.run()