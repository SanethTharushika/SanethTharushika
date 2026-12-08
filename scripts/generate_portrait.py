
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps

# Project paths
ROOT_DIR = Path(__file__).resolve().parent.parent

SOURCE_DIR = ROOT_DIR / "assets" / "source"
OUTPUT_DIR = ROOT_DIR / "assets" / "generated"

SOURCE_IMAGE = SOURCE_DIR / "profile.jpg"
OUTPUT_IMAGE = OUTPUT_DIR / "portrait.png"

# Create directories
SOURCE_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

SIZE = 96
FINAL_SIZE = 512


def create_placeholder():

    image = Image.new("RGB", (SIZE, SIZE), "#071426")
    draw = ImageDraw.Draw(image)

    # Background neon decoration
    draw.rectangle((5, 5, 90, 90), outline="#164e63")

    # Head
    draw.ellipse(
        (28, 13, 68, 60),
        fill="#0891b2"
    )

    # Hair
    draw.polygon(
        [(27, 36), (29, 17), (42, 9),
         (62, 15), (70, 35), (61, 28),
         (50, 22), (37, 29)],
        fill="#0f172a"
    )

    # Face
    draw.rectangle((36, 36, 60, 55), fill="#38bdf8")

    # Eyes
    draw.rectangle((39, 39, 43, 42), fill="#071426")
    draw.rectangle((53, 39, 57, 42), fill="#071426")

    # Neck
    draw.rectangle((40, 55, 56, 68), fill="#0891b2")

    # Shoulders
    draw.polygon(
        [(40, 63), (24, 70), (14, 90),
         (82, 90), (72, 70), (56, 63)],
        fill="#164e63"
    )

    # Neon highlights
    draw.line((14, 90, 82, 90), fill="#22d3ee", width=2)
    draw.rectangle((8, 8, 12, 12), fill="#22d3ee")
    draw.rectangle((84, 8, 88, 12), fill="#22d3ee")

    return image


def process_photo():

    # Use placeholder if no personal photo exists
    if not SOURCE_IMAGE.exists():
        print("No personal photo found.")
        print("Generating placeholder portrait...")
        image = create_placeholder()

    else:
        print("Processing your photograph...")

        original = Image.open(SOURCE_IMAGE).convert("RGB")

        # Crop into a square
        image = ImageOps.fit(
            original,
            (SIZE, SIZE),
            method=Image.Resampling.LANCZOS
        )

        # Convert to blue/cyan cyberpunk colors
        image = ImageOps.grayscale(image)
        image = ImageOps.posterize(image, 3)

        image = ImageOps.colorize(
            image,
            black="#061426",
            white="#22d3ee"
        )

    # Pixelated enlargement
    image = image.resize(
        (FINAL_SIZE, FINAL_SIZE),
        Image.Resampling.NEAREST
    )

    # Save output
    image.save(OUTPUT_IMAGE)

    print("\nPortrait generated successfully!")
    print(f"Output: {OUTPUT_IMAGE}")


if __name__ == "__main__":
    process_photo()
