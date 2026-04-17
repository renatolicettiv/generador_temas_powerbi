import json
import os
from colors_set import generate_palette

base_color = "#001a41"  # color base en formato hexadecimal

palette = [base_color] + generate_palette(base_color, 5)

BASE_PATH = os.path.dirname(__file__)
theme_path = os.path.join(BASE_PATH, "..", "themes", "theme_estandar.json")

with open(theme_path, "r") as f:
    theme = json.load(f)

theme["dataColors"] = palette

with open(theme_path, "w") as f:
    json.dump(theme, f, indent=2)

print(theme["dataColors"])

print("Theme actualizado automáticamente")