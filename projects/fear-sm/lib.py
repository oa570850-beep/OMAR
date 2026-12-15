"""مكتبة رسم ريلز «رجلٌ ينسى كلَّ شيء» (عمودي 1080x1920).
تعيد استعمال مكتبتي فيديو غيج والنوم، بعد ضبط مقاس اللوحة عموديًّا في كل الوحدات.
"""
import importlib.util
import os

DIR = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("gagelib", os.path.join(DIR, "..", "phineas-gage", "lib.py"))
_G = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_G)
W, H = 1080, 1920
IMG = os.path.join(DIR, "images")
for m in (_G.E, _G.P.E):
    m.W, m.H, m.IMG_OUT = W, H, IMG
for m in (_G, _G._L):
    m.W, m.H = W, H
globals().update({k: v for k, v in vars(_G).items() if not k.startswith("__") and k not in ("W", "H", "DIR")})

HENRY = dict(glasses=False, scarf=False, coat=(70, 96, 150))
MILNER = dict(glasses=True, scarf=False, coat=(232, 232, 226), long_coat=True)
GOLD_GLOW = (255, 200, 90)
