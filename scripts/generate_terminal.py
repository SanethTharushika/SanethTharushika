
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import imageio.v2 as imageio

ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT_DIR / "assets" / "generated"
OUTPUT_FILE = OUTPUT_DIR / "terminal.gif"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 900
HEIGHT = 420
BACKGROUND = "#071426"
CYAN = "#22d3ee"
GREEN = "#4ade80"
WHITE = "#e2e8f0"
MUTED = "#64748b"

FONT_SIZE = 20
TOTAL_FRAMES = 70


def get_font(size):
    try:
        return ImageFont.truetype("consola.ttf", size)
    except OSError:
        return ImageFont.load_default(size=size)


def create_frame(frame_number):
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)

    title_font = get_font(18)
    font = get_font(FONT_SIZE)

    # Terminal window
    draw.rounded_rectangle(
        (20, 20, 880, 400),
        radius=18,
        fill="#0b1b30",
        outline="#164e63",
        width=2
    )

    # Header
    draw.rounded_rectangle(
        (20, 20, 880, 70),
        radius=16,
        fill="#10243b"
    )

    draw.ellipse((42, 39, 54, 51), fill="#fb7185")
    draw.ellipse((64, 39, 76, 51), fill="#fbbf24")
    draw.ellipse((86, 39, 98, 51), fill="#4ade80")

    draw.text(
        (125, 34),
        "SANETH@DEVELOPER: ~",
        font=title_font,
        fill=CYAN
    )

    commands = [
        ("$ whoami", "SanethTharushika"),
        ("$ role", "Computer Science Undergraduate"),
        ("$ skills", "React | PHP | Python | Node.js"),
        ("$ focus", "Full Stack Development"),
        ("$ status", "Building something awesome...")
    ]

    start_x = 55
    start_y = 105
    line_gap = 53

    typing_speed = 12
    visible_lines = frame_number // typing_speed

    for index, (command, output) in enumerate(commands):
        y = start_y + index * line_gap

        if index > visible_lines:
            break

        draw.text(
            (start_x, y),
            command,
            font=font,
            fill=GREEN
        )

        if index < visible_lines:
            draw.text(
                (start_x + 25, y + 25),
                output,
                font=get_font(16),
                fill=WHITE
            )

        elif index == visible_lines:
            typed_chars = (
                frame_number % typing_speed
            ) * len(output) // typing_speed

            draw.text(
                (start_x + 25, y + 25),
                output[:typed_chars],
                font=get_font(16),
                fill=WHITE
            )

    # Blinking cursor
    if frame_number % 2 == 0:
        cursor_y = min(
            start_y + visible_lines * line_gap + 28,
            365
        )

        draw.rectangle(
            (start_x, cursor_y, start_x + 11, cursor_y + 20),
            fill=CYAN
        )

    # Footer
    draw.text(
        (55, 370),
        "SYSTEM ONLINE  |  GITHUB PROFILE TERMINAL",
        font=get_font(12),
        fill=MUTED
    )

    return image


def generate_terminal():
    frames = [
        create_frame(frame_number)
        for frame_number in range(TOTAL_FRAMES)
    ]

    imageio.mimsave(
        OUTPUT_FILE,
        frames,
        duration=0.12,
        loop=0
    )

    print("Terminal animation generated successfully!")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_terminal()
