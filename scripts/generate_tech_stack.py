
from pathlib import Path
from xml.sax.saxutils import escape

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT_DIR / "pins"
OUTPUT_FILE = OUTPUT_DIR / "tech_stack.svg"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# DESIGN SETTINGS
# --------------------------------------------------

WIDTH = 1000
HEIGHT = 790

CARD_WIDTH = 220
CARD_HEIGHT = 140

COLUMNS = 4
GAP_X = 15
GAP_Y = 15

START_X = (WIDTH - (CARD_WIDTH * COLUMNS + GAP_X * (COLUMNS - 1))) / 2
START_Y = 120


# --------------------------------------------------
# TECHNOLOGIES
# --------------------------------------------------

technologies = [

    # FRONTEND
    {
        "name": "React",
        "category": "FRONTEND",
        "symbol": "RE",
        "color": "#61DAFB",
        "description": "UI Development"
    },
    {
        "name": "JavaScript",
        "category": "LANGUAGE",
        "symbol": "JS",
        "color": "#F7DF1E",
        "description": "Programming"
    },
    {
        "name": "HTML5",
        "category": "FRONTEND",
        "symbol": "HTML",
        "color": "#E34F26",
        "description": "Web Structure"
    },
    {
        "name": "CSS3",
        "category": "FRONTEND",
        "symbol": "CSS",
        "color": "#1572B6",
        "description": "Web Styling"
    },
    {
        "name": "Tailwind CSS",
        "category": "FRONTEND",
        "symbol": "TW",
        "color": "#38BDF8",
        "description": "Utility CSS"
    },
    {
        "name": "React Native",
        "category": "MOBILE",
        "symbol": "RN",
        "color": "#61DAFB",
        "description": "Mobile Development"
    },
    {
        "name": "Vite",
        "category": "FRONTEND",
        "symbol": "VT",
        "color": "#A78BFA",
        "description": "Build Tool"
    },

    # BACKEND
    {
        "name": "Node.js",
        "category": "BACKEND",
        "symbol": "N",
        "color": "#68A063",
        "description": "JavaScript Runtime"
    },
    {
        "name": "Express.js",
        "category": "BACKEND",
        "symbol": "EX",
        "color": "#A3E635",
        "description": "Server Framework"
    },
    {
        "name": "PHP",
        "category": "BACKEND",
        "symbol": "PHP",
        "color": "#A78BFA",
        "description": "Web Development"
    },
    {
        "name": "Python",
        "category": "LANGUAGE",
        "symbol": "Py",
        "color": "#FFD43B",
        "description": "Programming"
    },

    # DATABASE
    {
        "name": "MongoDB",
        "category": "DATABASE",
        "symbol": "MDB",
        "color": "#47A248",
        "description": "NoSQL Database"
    },
    {
        "name": "Mongoose",
        "category": "DATABASE",
        "symbol": "MG",
        "color": "#880000",
        "description": "ODM Library"
    },

    # TOOLS
    {
        "name": "Git",
        "category": "TOOLS",
        "symbol": "GIT",
        "color": "#F05032",
        "description": "Version Control"
    },
    {
        "name": "GitHub",
        "category": "TOOLS",
        "symbol": "GH",
        "color": "#E2E8F0",
        "description": "Code Hosting"
    },
    {
        "name": "VS Code",
        "category": "TOOLS",
        "symbol": "VS",
        "color": "#007ACC",
        "description": "Code Editor"
    }
]


# --------------------------------------------------
# SVG HEADER
# --------------------------------------------------

svg = f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="{WIDTH}"
     height="{HEIGHT}"
     viewBox="0 0 {WIDTH} {HEIGHT}">

  <defs>

    <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#071426"/>
      <stop offset="100%" stop-color="#0B1D32"/>
    </linearGradient>

    <pattern id="grid" width="25" height="25"
             patternUnits="userSpaceOnUse">
      <path d="M25 0H0V25"
            fill="none"
            stroke="#16324A"
            stroke-width="0.7"/>
    </pattern>

    <filter id="glow">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

  </defs>

  <!-- Background -->
  <rect width="100%" height="100%" rx="18"
        fill="url(#background)"/>

  <rect width="100%" height="100%" rx="18"
        fill="url(#grid)" opacity="0.65"/>

  <rect x="2" y="2" width="996" height="786"
        rx="17"
        fill="none"
        stroke="#164E63"
        stroke-width="2"/>

  <!-- Header -->
  <circle cx="30" cy="35" r="5" fill="#22D3EE"/>

  <text x="47" y="41"
        fill="#22D3EE"
        font-family="monospace"
        font-size="20"
        font-weight="bold">
    [ TECH_STACK ]
  </text>

  <text x="970" y="40"
        fill="#34D399"
        font-family="monospace"
        font-size="12"
        text-anchor="end">
    ● ACTIVE
  </text>

  <path d="M25 60 H975"
        stroke="#164E63"
        stroke-width="1"/>

  <text x="500" y="91"
        fill="#94A3B8"
        font-family="monospace"
        font-size="12"
        text-anchor="middle"
        letter-spacing="3">
    TECHNOLOGIES I WORK WITH
  </text>
"""


# --------------------------------------------------
# GENERATE TECHNOLOGY CARDS
# --------------------------------------------------

for index, tech in enumerate(technologies):

    column = index % COLUMNS
    row = index // COLUMNS

    x = START_X + column * (CARD_WIDTH + GAP_X)
    y = START_Y + row * (CARD_HEIGHT + GAP_Y)

    color = tech["color"]

    name = escape(tech["name"])
    category = escape(tech["category"])
    symbol = escape(tech["symbol"])
    description = escape(tech["description"])

    svg += f"""
    <g>

      <!-- Card -->
      <rect x="{x}" y="{y}"
            width="{CARD_WIDTH}"
            height="{CARD_HEIGHT}"
            rx="12"
            fill="#0B2035"
            stroke="{color}"
            stroke-opacity="0.65"
            stroke-width="1.5"/>

      <!-- Top accent -->
      <path d="M{x + 15} {y}
               H{x + CARD_WIDTH - 15}"
            stroke="{color}"
            stroke-width="3"
            filter="url(#glow)"/>

      <!-- Category -->
      <text x="{x + CARD_WIDTH / 2}"
            y="{y + 30}"
            text-anchor="middle"
            fill="#64748B"
            font-family="monospace"
            font-size="10"
            letter-spacing="1">
        {category}
      </text>

      <!-- Technology symbol -->
      <text x="{x + CARD_WIDTH / 2}"
            y="{y + 76}"
            text-anchor="middle"
            fill="{color}"
            font-family="Arial, sans-serif"
            font-size="27"
            font-weight="bold">
        {symbol}
      </text>

      <!-- Technology name -->
      <text x="{x + CARD_WIDTH / 2}"
            y="{y + 105}"
            text-anchor="middle"
            fill="#E2E8F0"
            font-family="Arial, sans-serif"
            font-size="16"
            font-weight="bold">
        {name}
      </text>

      <!-- Description -->
      <text x="{x + CARD_WIDTH / 2}"
            y="{y + 125}"
            text-anchor="middle"
            fill="#94A3B8"
            font-family="monospace"
            font-size="10">
        {description}
      </text>

    </g>
    """


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

svg += """
  <path d="M25 755 H975"
        stroke="#164E63"
        stroke-width="1"/>

  <text x="500" y="777"
        fill="#22D3EE"
        font-family="monospace"
        font-size="10"
        text-anchor="middle"
        letter-spacing="2">
    [ BUILDING • LEARNING • CREATING ]
  </text>

</svg>
"""


# --------------------------------------------------
# SAVE SVG
# --------------------------------------------------

OUTPUT_FILE.write_text(svg, encoding="utf-8")

print("Technology stack generated successfully!")
print(f"Technologies: {len(technologies)}")
print(f"Output: {OUTPUT_FILE}")
