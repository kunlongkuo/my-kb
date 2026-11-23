from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).parent
SOURCE = ROOT / "raw_truck.png"
OUTPUT = ROOT / "小馬租賃_5噸加長型框式小貨車.png"
FONT = Path(r"I:\Mark\my-kb\skills\script2film\projects\forklift\code_lecture-tech\B1\fonts\NotoSansTC-Variable.ttf")
TEXT = "小馬租賃貨車"

image = Image.open(SOURCE).convert("RGB")
font = ImageFont.truetype(str(FONT), 78)
font.set_variation_by_axes([820])
draw = ImageDraw.Draw(image)

# The generated truck has a broad, light-colored side panel. Place the exact brand copy
# there as a clean printed decal; this avoids relying on the image model for CJK lettering.
draw.text(
    (1080, 520),
    TEXT,
    font=font,
    fill=(22, 67, 112),
    anchor="mm",
    stroke_width=1,
    stroke_fill=(240, 245, 249),
)

image.save(OUTPUT, format="PNG", optimize=True)
print(OUTPUT)
