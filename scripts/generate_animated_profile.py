import json
from pathlib import Path
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT_DIR / "pins"

STATS_FILE = OUTPUT_DIR / "stats.json"
PORTRAIT_FILE = ROOT_DIR / "assets" / "generated" / "portrait.png"
OUTPUT_FILE = OUTPUT_DIR / "profile.gif"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# DESIGN SETTINGS
# --------------------------------------------------

WIDTH = 1000
HEIGHT = 680

BACKGROUND = "#071426"
PANEL = "#0b1c2e"
HEADER = "#0f2033"
BORDER = "#164e63"

CYAN = "#22d3ee"
BLUE = "#3b82f6"
GREEN = "#4ade80"
WHITE = "#f8fafc"
MUTED = "#64748b"

FONT_PATHS = [
    "C:/Windows/Fonts/consola.ttf",
    "C:/Windows/Fonts/lucon.ttf",
    "C:/Windows/Fonts/cour.ttf"
]


def get_font(size):
    for font_path in FONT_PATHS:
        if Path(font_path).exists():
            return ImageFont.truetype(font_path, size)

    return ImageFont.load_default()


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

def load_stats():
    if STATS_FILE.exists():
        try:
            return json.loads(
                STATS_FILE.read_text(encoding="utf-8")
            )
        except (json.JSONDecodeError, OSError):
            print("Could not read stats.json. Using placeholders.")

    return {}


def load_portrait():
    if PORTRAIT_FILE.exists():
        portrait = Image.open(PORTRAIT_FILE).convert("RGBA")
        portrait = portrait.resize(
            (150, 150),
            Image.Resampling.LANCZOS
        )
        return portrait

    # Fallback portrait
    portrait = Image.new("RGBA", (150, 150), "#102d46")
    draw = ImageDraw.Draw(portrait)

    draw.ellipse((35, 12, 115, 100), fill=CYAN)
    draw.polygon(
        [(35, 75), (15, 145), (135, 145), (115, 75)],
        fill="#164e63"
    )

    return portrait


# --------------------------------------------------
# DRAW STATIC DASHBOARD
# --------------------------------------------------

def draw_dashboard(completed_lines, current_command="", current_output=""):

    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)

    title_font = get_font(14)
    section_font = get_font(13)
    terminal_font = get_font(14)
    small_font = get_font(11)
    name_font = get_font(24)
    stat_font = get_font(20)

    # Background grid
    for x in range(0, WIDTH, 30):
        draw.line((x, 0, x, HEIGHT), fill="#0c2238", width=1)

    for y in range(0, HEIGHT, 30):
        draw.line((0, y, WIDTH, y), fill="#0c2238", width=1)

    # Main window
    draw.rounded_rectangle(
        (25, 25, 975, 535),
        radius=16,
        fill="#07111f",
        outline=BORDER,
        width=2
    )

    # Header
    draw.rounded_rectangle(
        (25, 25, 975, 73),
        radius=16,
        fill=HEADER
    )

    draw.rectangle((25, 57, 975, 73), fill=HEADER)

    for x, color in [
        (52, "#ef4444"),
        (73, "#f59e0b"),
        (94, "#22c55e")
    ]:
        draw.ellipse((x - 6, 43, x + 6, 55), fill=color)

    header_text = "SANETH@GITHUB: ~/developer-profile"

    draw.text(
        (500, 49),
        header_text,
        font=title_font,
        fill="#94a3b8",
        anchor="mm"
    )

    # Session information
    draw.text(
        (55, 105),
        "> DEVELOPER PROFILE INITIALIZED",
        font=section_font,
        fill=CYAN
    )

    draw.text(
        (55, 132),
        "TERMINAL SESSION: ACTIVE",
        font=small_font,
        fill=MUTED
    )

    draw.ellipse(
        (935, 102, 947, 114),
        fill=GREEN
    )

    # Left profile panel
    draw.rounded_rectangle(
        (55, 165, 445, 475),
        radius=12,
        fill=PANEL,
        outline=BORDER,
        width=1
    )

    draw.text(
        (80, 190),
        "[ USER_PROFILE ]",
        font=section_font,
        fill=CYAN
    )

    # Portrait
    portrait = load_portrait()

    mask = Image.new("L", (150, 150), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.ellipse((0, 0, 149, 149), fill=255)

    # Cyan outer glow
    glow = Image.new("RGBA", image.size, (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)

    glow_draw.ellipse(
        (169, 211, 331, 373),
        outline=CYAN,
        width=5
    )

    glow = glow.filter(ImageFilter.GaussianBlur(7))
    image = Image.alpha_composite(
        image.convert("RGBA"),
        glow
    ).convert("RGB")

    image.paste(
        portrait,
        (175, 217),
        mask
    )

    draw = ImageDraw.Draw(image)

    draw.ellipse(
        (174, 216, 326, 368),
        outline=CYAN,
        width=2
    )

    draw.text(
        (250, 405),
        "SanethTharushika",
        font=name_font,
        fill=WHITE,
        anchor="mm"
    )

    draw.text(
        (250, 433),
        "SOFTWARE DEVELOPER",
        font=section_font,
        fill=CYAN,
        anchor="mm"
    )

    draw.text(
        (250, 455),
        "BUILDING | LEARNING | CREATING",
        font=small_font,
        fill=MUTED,
        anchor="mm"
    )

    # Right terminal panel
    draw.rounded_rectangle(
        (470, 165, 945, 475),
        radius=12,
        fill=PANEL,
        outline=BORDER,
        width=1
    )

    draw.text(
        (500, 190),
        "[ TERMINAL_OUTPUT ]",
        font=section_font,
        fill=CYAN
    )

    # Terminal output
    commands = [
        ("whoami", "SanethTharushika"),
        ("role", "Computer Science Undergraduate"),
        ("focus", "Full Stack Development"),
        ("stack", "React | Express | PHP | Python | JavaScript"),
        ("status", "Building something awesome...")
    ]

    start_y = 225
    line_gap = 49

    for index, (command, output) in enumerate(completed_lines):

        y = start_y + index * line_gap

        draw.text(
            (500, y),
            f"$ {command}",
            font=terminal_font,
            fill=GREEN
        )

        draw.text(
            (520, y + 20),
            output,
            font=get_font(12),
            fill=WHITE
        )

    # Current command being typed
    current_index = len(completed_lines)

    if current_index < len(commands):
        y = start_y + current_index * line_gap

        draw.text(
            (500, y),
            f"$ {current_command}",
            font=terminal_font,
            fill=GREEN
        )

        draw.text(
            (520, y + 20),
            current_output,
            font=get_font(12),
            fill=WHITE
        )

        # Blinking cursor
        if current_command or current_output:
            if len(current_output) > 0:
                cursor_text = current_output
                cursor_font = get_font(12)
                cursor_x = 520 + draw.textlength(
                    cursor_text,
                    font=cursor_font
                )
                cursor_y = y + 20
            else:
                cursor_text = "$ " + current_command
                cursor_x = 500 + draw.textlength(
                    cursor_text,
                    font=terminal_font
                )
                cursor_y = y

            cursor_height = 15 if current_output else 17

            draw.rectangle(
                (
                    cursor_x + 2,
                    cursor_y + 2,
                    cursor_x + 8,
                    cursor_y + cursor_height
                ),
                fill=CYAN
            )

    # GitHub statistics
    # stats = load_stats()

    # draw.rounded_rectangle(
    #     (55, 500, 945, 605),
    #     radius=12,
    #     fill=PANEL,
    #     outline=BORDER,
    #     width=1
    # )

    # draw.text(
    #     (80, 520),
    #     "[ GITHUB_STATISTICS ]",
    #     font=section_font,
    #     fill=CYAN
    # )

    # stat_items = [
    #     ("REPOSITORIES", stats.get("repositories", "--")),
    #     ("STARS", stats.get("stars", "--")),
    #     ("FOLLOWERS", stats.get("followers", "--")),
    #     ("FOLLOWING", stats.get("following", "--"))
    # ]

    # stat_positions = [170, 390, 610, 830]

    # for (label, value), x in zip(stat_items, stat_positions):

    #     draw.text(
    #         (x, 554),
    #         label,
    #         font=small_font,
    #         fill=MUTED,
    #         anchor="mm"
    #     )

    #     draw.text(
    #         (x, 581),
    #         str(value),
    #         font=stat_font,
    #         fill=WHITE,
    #         anchor="mm"
    #     )

    # Footer
    generated_date = datetime.now().strftime("%Y-%m-%d")

    draw.text(
        (55, 510),
        f"GENERATED: {generated_date}",
        font=small_font,
        fill="#475569"
    )

    draw.text(
        (945, 510),
        "[ END OF SESSION ]",
        font=small_font,
        fill=CYAN,
        anchor="ra"
    )

    return image


# --------------------------------------------------
# GENERATE TYPEWRITER ANIMATION
# --------------------------------------------------

def generate_animation():

    commands = [
        ("whoami", "SanethTharushika"),
        ("role", "Computer Science Undergraduate"),
        ("focus", "Full Stack Development"),
        ("stack", "React | Express | PHP | Python | JavaScript"),
        ("status", "Building something awesome...")
    ]

    frames = []
    completed_lines = []

    # Initial empty terminal
    frames.append(
        draw_dashboard(completed_lines).convert("P", palette=Image.Palette.ADAPTIVE)
    )

    for command, output in commands:

        # Type the command
        for length in range(1, len(command) + 1, 2):

            partial_command = command[:length]

            frame = draw_dashboard(
                completed_lines,
                partial_command,
                ""
            )

            frames.append(
                frame.convert("P", palette=Image.Palette.ADAPTIVE)
            )

        # Ensure the full command appears
        frame = draw_dashboard(
            completed_lines,
            command,
            ""
        )

        frames.append(
            frame.convert("P", palette=Image.Palette.ADAPTIVE)
        )

        # Type the command output
        for length in range(1, len(output) + 1, 2):

            partial_output = output[:length]

            frame = draw_dashboard(
                completed_lines,
                command,
                partial_output
            )

            frames.append(
                frame.convert("P", palette=Image.Palette.ADAPTIVE)
            )

        # Complete the current line
        completed_lines.append((command, output))

        frame = draw_dashboard(completed_lines)

        frames.append(
            frame.convert("P", palette=Image.Palette.ADAPTIVE)
        )

    # Hold the completed terminal for 10 seconds before restarting
    final_frame = draw_dashboard(completed_lines).convert(
        "P",
        palette=Image.Palette.ADAPTIVE
    )

    for _ in range(111):
        frames.append(final_frame.copy())

    # Save animated GIF
    frames[0].save(
        OUTPUT_FILE,
        save_all=True,
        append_images=frames[1:],
        duration=90,
        loop=0,
        optimize=True
    )

    print("\nAnimated developer dashboard generated!")
    print(f"Output: {OUTPUT_FILE}")
    print(f"Frames: {len(frames)}")


if __name__ == "__main__":
    generate_animation()
