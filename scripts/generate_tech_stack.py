
from pathlib import Path
from xml.sax.saxutils import escape

# Project paths
ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT_DIR / "pins"
OUTPUT_FILE = OUTPUT_DIR / "tech_stack.svg"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# SVG dimensions
WIDTH = 1000
HEIGHT = 390

# Technology categories
CATEGORIES = [
    {
        "name": "FRONTEND",
        "color": "#22D3EE",
        "technologies": [
            ("React", "RE", "#61DAFB"),
            ("JavaScript", "JS", "#F7DF1E"),
            ("HTML5", "HT", "#E34F26"),
            ("CSS3", "CS", "#1572B6"),
            ("Tailwind CSS", "TW", "#38BDF8"),
            ("React Native", "RN", "#61DAFB"),
            ("Vite", "VT", "#A78BFA"),
        ],
    },
    {
        "name": "BACKEND",
        "color": "#A3E635",
        "technologies": [
            ("Node.js", "ND", "#68A063"),
            ("Express.js", "EX", "#A3E635"),
            ("PHP", "PHP", "#A78BFA"),
            ("Python", "PY", "#FFD43B"),
        ],
    },
    {
        "name": "DATABASE",
        "color": "#FBBF24",
        "technologies": [
            ("MongoDB", "MDB", "#47A248"),
            ("Mongoose", "MG", "#880000"),
        ],
    },
    {
        "name": "TOOLS",
        "color": "#C084FC",
        "technologies": [
            ("Git", "GT", "#F05032"),
            ("GitHub", "GH", "#E2E8F0"),
            ("VS Code", "VS", "#007ACC"),
        ],
    },
]

# Layout settings
CATEGORY_X = 45
TECH_START_X = 185
ROW_START_Y = 115
ROW_GAP = 66

CARD_HEIGHT = 42
CARD_GAP = 9


def card_width(name):
    """Calculate a compact card width based on the technology name."""
    return max(82, min(128, 55 + len(name) * 6.2))


def generate_svg():
    svg = []

    svg.append(f'''<svg xmlns="http://www.w3.org/2000/svg"
     width="{WIDTH}"
     height="{HEIGHT}"
     viewBox="0 0 {WIDTH} {HEIGHT}">

  <defs>
    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#071426"/>
      <stop offset="55%" stop-color="#0B1B32"/>
      <stop offset="100%" stop-color="#06111F"/>
    </linearGradient>

    <linearGradient id="headerGlow">
      <stop offset="0%" stop-color="#06B6D4"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>

    <pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse">
      <path d="M 25 0 L 0 0 0 25"
            fill="none"
            stroke="#164E63"
            stroke-width="0.6"
            opacity="0.35"/>
    </pattern>

    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <!-- Background -->
  <rect width="100%" height="100%" rx="18" fill="url(#background)"/>
  <rect width="100%" height="100%" rx="18" fill="url(#grid)"/>

  <!-- Outer border -->
  <rect x="2" y="2"
        width="{WIDTH - 4}" height="{HEIGHT - 4}"
        rx="17"
        fill="none"
        stroke="#164E63"
        stroke-width="2"/>

  <!-- Header -->
  <rect x="35" y="30" width="4" height="30"
        rx="2" fill="url(#headerGlow)"/>

  <text x="52" y="49"
        fill="#67E8F9"
        font-family="Consolas, monospace"
        font-size="19"
        font-weight="bold"
        letter-spacing="2">
    [ TECH_STACK ]
  </text>

  <text x="52" y="69"
        fill="#64748B"
        font-family="Consolas, monospace"
        font-size="9"
        letter-spacing="1.5">
    TECHNOLOGIES I WORK WITH
  </text>

  <circle cx="915" cy="44" r="4" fill="#22C55E" filter="url(#glow)"/>

  <text x="928" y="48"
        fill="#94A3B8"
        font-family="Consolas, monospace"
        font-size="10">
    ACTIVE
  </text>

  <line x1="35" y1="88" x2="965" y2="88"
        stroke="#164E63"
        stroke-width="1"/>
''')

    # Category rows and technology cards
    for index, category in enumerate(CATEGORIES):
        row_y = ROW_START_Y + index * ROW_GAP
        category_color = category["color"]

        # Category indicator
        svg.append(f'''
  <rect x="{CATEGORY_X}" y="{row_y + 8}"
        width="3" height="25"
        rx="1.5"
        fill="{category_color}"/>

  <text x="{CATEGORY_X + 13}" y="{row_y + 24}"
        fill="{category_color}"
        font-family="Consolas, monospace"
        font-size="10"
        font-weight="bold"
        letter-spacing="1">
    {escape(category["name"])}
  </text>
''')

        current_x = TECH_START_X

        for name, abbreviation, color in category["technologies"]:
            width = card_width(name)

            svg.append(f'''
  <!-- {escape(name)} -->
  <g>
    <rect x="{current_x}" y="{row_y}"
          width="{width}" height="{CARD_HEIGHT}"
          rx="8"
          fill="#0D2036"
          stroke="{color}"
          stroke-width="1"
          stroke-opacity="0.55"/>

    <rect x="{current_x + 7}" y="{row_y + 7}"
          width="27" height="27"
          rx="6"
          fill="{color}"
          fill-opacity="0.13"/>

    <text x="{current_x + 20.5}" y="{row_y + 24}"
          text-anchor="middle"
          fill="{color}"
          font-family="Consolas, monospace"
          font-size="9"
          font-weight="bold">
      {escape(abbreviation)}
    </text>

    <text x="{current_x + 41}" y="{row_y + 25}"
          fill="#E2E8F0"
          font-family="Arial, sans-serif"
          font-size="10.5"
          font-weight="bold">
      {escape(name)}
    </text>
  </g>
''')

            current_x += width + CARD_GAP

    # Footer
    svg.append(f'''
  <line x1="35" y1="365" x2="965" y2="365"
        stroke="#164E63"
        stroke-width="1"/>

  <text x="45" y="380"
        fill="#475569"
        font-family="Consolas, monospace"
        font-size="9">
    SANETH THARUSHIKA // DEVELOPER PROFILE
  </text>

  <text x="955" y="380"
        text-anchor="end"
        fill="#22D3EE"
        font-family="Consolas, monospace"
        font-size="9">
    16 TECHNOLOGIES
  </text>

</svg>
''')

    OUTPUT_FILE.write_text("\n".join(svg), encoding="utf-8")

    print("Tech Stack SVG generated successfully!")
    print(f"Output: {OUTPUT_FILE}")
    print(f"Dimensions: {WIDTH} x {HEIGHT}")
    print("Categories: 4")
    print("Technologies: 16")


if __name__ == "__main__":
    generate_svg()
