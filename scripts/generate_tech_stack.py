
from pathlib import Path

# Project paths
ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT_DIR / "pins"
OUTPUT_FILE = OUTPUT_DIR / "tech_stack.svg"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

WIDTH = 1000
HEIGHT = 390

technologies = [
    {
        "name": "React",
        "category": "FRONTEND",
        "symbol": "⚛",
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
        "name": "Express",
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
    }
]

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

    <pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse">
      <path d="M25 0H0V25" fill="none"
            stroke="#16324A" stroke-width="0.7"/>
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

  <rect x="2" y="2" width="996" height="386"
        rx="17" fill="none"
        stroke="#164E63" stroke-width="2"/>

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
        stroke="#164E63" stroke-width="1"/>

  <text x="500" y="91"
        fill="#94A3B8"
        font-family="monospace"
        font-size="12"
        text-anchor="middle"
        letter-spacing="3">
    TECHNOLOGIES I WORK WITH
  </text>
"""

# Technology cards
card_width = 174
card_height = 215
gap = 17
total_width = (card_width * 5) + (gap * 4)
start_x = (WIDTH - total_width) / 2
card_y = 120

for index, tech in enumerate(technologies):
    x = start_x + index * (card_width + gap)
    color = tech["color"]

    svg += f"""
    <g>
      <!-- Card -->
      <rect x="{x}" y="{card_y}"
            width="{card_width}" height="{card_height}"
            rx="12"
            fill="#0B2035"
            stroke="{color}"
            stroke-opacity="0.65"
            stroke-width="1.5"/>

      <!-- Top accent -->
      <path d="M{x + 15} {card_y}
               H{x + card_width - 15}"
            stroke="{color}"
            stroke-width="3"
            filter="url(#glow)"/>

      <!-- Category -->
      <text x="{x + card_width / 2}"
            y="{card_y + 30}"
            text-anchor="middle"
            fill="#64748B"
            font-family="monospace"
            font-size="10"
            letter-spacing="1">
        {tech["category"]}
      </text>

      <!-- Technology symbol -->
      <text x="{x + card_width / 2}"
            y="{card_y + 112}"
            text-anchor="middle"
            fill="{color}"
            font-family="Arial, sans-serif"
            font-size="48"
            font-weight="bold">
        {tech["symbol"]}
      </text>

      <!-- Technology name -->
      <text x="{x + card_width / 2}"
            y="{card_y + 153}"
            text-anchor="middle"
            fill="#E2E8F0"
            font-family="Arial, sans-serif"
            font-size="17"
            font-weight="bold">
        {tech["name"]}
      </text>

      <!-- Description -->
      <text x="{x + card_width / 2}"
            y="{card_y + 181}"
            text-anchor="middle"
            fill="#94A3B8"
            font-family="monospace"
            font-size="10">
        {tech["description"]}
      </text>
    </g>
    """

# Footer
svg += """
  <path d="M25 355 H975"
        stroke="#164E63" stroke-width="1"/>

  <text x="500" y="375"
        fill="#22D3EE"
        font-family="monospace"
        font-size="10"
        text-anchor="middle"
        letter-spacing="2">
    [ BUILDING • LEARNING • CREATING ]
  </text>

</svg>
"""

OUTPUT_FILE.write_text(svg, encoding="utf-8")

print("Technology stack generated successfully!")
print(f"Output: {OUTPUT_FILE}")
