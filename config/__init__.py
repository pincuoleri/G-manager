import os

__all__ = [
    "BASE_DIR", "SCREEN_FILE",
]


# 根目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 截屏输出路径
_SCREEN_DIR = os.path.join(BASE_DIR.__str__(), "screen")

if not os.path.isdir(_SCREEN_DIR):
    os.mkdir(_SCREEN_DIR)

SCREEN_FILE = os.path.join(_SCREEN_DIR, "screen_snap.png")
