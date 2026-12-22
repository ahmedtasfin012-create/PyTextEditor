
from PIL import Image, ImageDraw, ImageFont

# Create a high-resolution icon
size = 512

image = Image.new(
    "RGBA",
    (size, size),
    (30, 65, 110, 255)
)

draw = ImageDraw.Draw(image)

# Rounded background
draw.rounded_rectangle(
    (20, 20, 492, 492),
    radius=100,
    fill=(30, 65, 110, 255)
)

# Draw a white document
draw.rounded_rectangle(
    (125, 65, 385, 445),
    radius=25,
    fill=(245, 248, 255, 255)
)

# Draw document lines
for y in [160, 210, 260, 310]:
    draw.rounded_rectangle(
        (170, y, 340, y + 12),
        radius=6,
        fill=(70, 120, 190, 255)
    )

# Draw a blue pencil
draw.line(
    (165, 385, 335, 215),
    fill=(255, 170, 45, 255),
    width=28
)

draw.polygon(
    [(165, 385), (150, 410), (190, 395)],
    fill=(255, 170, 45, 255)
)

# Export Windows icon in multiple sizes
image.save(
    "pytext.ico",
    format="ICO",
    sizes=[
        (16, 16),
        (32, 32),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256)
    ]
)

print("PyText Editor icon created successfully!")
