"""مكتبة الرسم: تحمّل المكتبة المشتركة لريلز «مشاكل يومية» وتوجّه الصور إلى مجلد هذا المشروع."""
import importlib.util
import os

DIR = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("dailycommon", os.path.join(DIR, "..", "daily-common", "common.py"))
_C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_C)
_C.setup(os.path.join(DIR, "images"))
globals().update({k: v for k, v in vars(_C).items() if not k.startswith("__") and k != "DIR"})
