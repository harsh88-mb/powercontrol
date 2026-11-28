import os
from PIL import Image, ImageDraw

img = Image.new("RGBA", (256, 256))
draw = ImageDraw.Draw(img)

draw.rounded_rectangle(
    (4, 4, 252, 252),
    radius=55,
    fill="#171717"
)

draw.arc(
    (55, 55, 201, 201),
    start=-57,
    end=237,
    fill="#FF4444",
    width=19
)

draw.rounded_rectangle(
    (119, 34, 137, 128),
    radius=9,
    fill="#FF4444"
)

img.save("power.ico", sizes=[
    (16, 16), (32, 32), (48, 48),
    (64, 64), (128, 128), (256, 256)
])

print("Icon created successfully!")
print(os.path.abspath("power.ico"))