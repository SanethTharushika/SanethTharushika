
import base64
import json
from pathlib import Path
from datetime import datetime

# Project paths
ROOT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = ROOT_DIR / "pins"

OUTPUT_FILE = OUTPUT_DIR / "profile.svg"
STATS_FILE = OUTPUT_DIR / "stats.json"
PORTRAIT_FILE = ROOT_DIR / "assets" / "generated" / "portrait.png"

# Create output directory
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Current date
generated_date = datetime.now().strftime("%Y-%m-%d")


def generate_profile():

    # Load GitHub statistics
    stats = {}

    if STATS_FILE.exists():
        stats = json.loads(
            STATS_FILE.read_text(encoding="utf-8")
        )

    # Load generated portrait
    portrait_data = ""

    if PORTRAIT_FILE.exists():
        portrait_data = base64.b64encode(
            PORTRAIT_FILE.read_bytes()
        ).decode("utf-8")

        portrait_svg = f'''
        <image
            href="data:image/png;base64,{portrait_data}"
            x="182"
            y="227"
            width="136"
            height="136"
            preserveAspectRatio="xMidYMid slice"
            clip-path="url(#portraitClip)"
        />

        <circle cx="250" cy="295" r="68"
            fill="none"
            stroke="#22d3ee"
            stroke-width="2"
            filter="url(#glow)"/>
        '''
    else:
        portrait_svg = '''
        <circle cx="250" cy="295" r="68"
            fill="#102d46"
            stroke="#22d3ee"
            stroke-width="2"/>

        <text x="250" y="300"
            text-anchor="middle"
            fill="#22d3ee"
            font-size="12"
            font-family="monospace">
            NO PORTRAIT
        </text>
        '''

    # Generate SVG dashboard
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
    width="1000" height="680" viewBox="0 0 1000 680">

    <defs>
        <linearGradient id="background" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#071426"/>
            <stop offset="100%" stop-color="#020617"/>
        </linearGradient>

        <linearGradient id="cyan" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stop-color="#06b6d4"/>
            <stop offset="100%" stop-color="#3b82f6"/>
        </linearGradient>

        <pattern id="grid" width="30" height="30"
            patternUnits="userSpaceOnUse">
            <path d="M 30 0 L 0 0 0 30"
                fill="none" stroke="#164e63"
                stroke-width="0.5" opacity="0.3"/>
        </pattern>

        <filter id="glow">
            <feGaussianBlur stdDeviation="4" result="blur"/>
            <feMerge>
                <feMergeNode in="blur"/>
                <feMergeNode in="SourceGraphic"/>
            </feMerge>
        </filter>

        <clipPath id="portraitClip">
            <circle cx="250" cy="295" r="68"/>
        </clipPath>
    </defs>

    <!-- Background -->
    <rect width="1000" height="680" fill="url(#background)"/>
    <rect width="1000" height="680" fill="url(#grid)"/>

    <!-- Main terminal window -->
    <rect x="25" y="25" width="950" height="630"
        rx="16" fill="#07111f"
        stroke="#164e63" stroke-width="1.5"/>

    <!-- Terminal header -->
    <rect x="25" y="25" width="950" height="48"
        rx="16" fill="#0f2033"/>

    <path d="M25 57 V73 H975 V57"
        fill="#0f2033"/>

    <circle cx="52" cy="49" r="6" fill="#ef4444"/>
    <circle cx="73" cy="49" r="6" fill="#f59e0b"/>
    <circle cx="94" cy="49" r="6" fill="#22c55e"/>

    <text x="500" y="55"
        text-anchor="middle"
        fill="#94a3b8"
        font-size="14"
        font-family="monospace">
        SANETH@GITHUB: ~/developer-profile
    </text>

    <!-- Terminal status -->
    <text x="55" y="112"
        fill="#22d3ee"
        font-size="14"
        font-family="monospace">
        &gt; INITIALIZING DEVELOPER PROFILE...
    </text>

    <text x="55" y="139"
        fill="#64748b"
        font-size="12"
        font-family="monospace">
        SYSTEM STATUS: ONLINE
    </text>

    <circle cx="941" cy="108" r="5"
        fill="#22c55e" filter="url(#glow)"/>

    <!-- Left profile panel -->
    <rect x="55" y="165" width="390" height="310"
        rx="12" fill="#0b1c2e"
        stroke="#164e63"/>

    <text x="80" y="200"
        fill="#22d3ee"
        font-size="13"
        font-family="monospace">
        [ USER_PROFILE ]
    </text>

    <!-- Custom cyberpunk portrait -->
    {portrait_svg}

    <text x="250" y="405"
        text-anchor="middle"
        fill="#f8fafc"
        font-size="25"
        font-weight="bold"
        font-family="monospace">
        SanethTharushika
    </text>

    <text x="250" y="433"
        text-anchor="middle"
        fill="#22d3ee"
        font-size="13"
        font-family="monospace">
        SOFTWARE DEVELOPER
    </text>

    <text x="250" y="455"
        text-anchor="middle"
        fill="#64748b"
        font-size="11"
        font-family="monospace">
        BUILDING • LEARNING • CREATING
    </text>

    <!-- Right system information panel -->
    <rect x="470" y="165" width="475" height="310"
        rx="12" fill="#0b1c2e"
        stroke="#164e63"/>

    <text x="500" y="200"
        fill="#22d3ee"
        font-size="13"
        font-family="monospace">
        [ SYSTEM_INFORMATION ]
    </text>

    <text x="500" y="245"
        fill="#64748b"
        font-size="13"
        font-family="monospace">
        USERNAME
    </text>

    <text x="650" y="245"
        fill="#f8fafc"
        font-size="15"
        font-family="monospace">
        SanethTharushika
    </text>

    <text x="500" y="290"
        fill="#64748b"
        font-size="13"
        font-family="monospace">
        LOCATION
    </text>

    <text x="650" y="290"
        fill="#f8fafc"
        font-size="15"
        font-family="monospace">
        Sri Lanka
    </text>

    <text x="500" y="335"
        fill="#64748b"
        font-size="13"
        font-family="monospace">
        ROLE
    </text>

    <text x="650" y="335"
        fill="#f8fafc"
        font-size="15"
        font-family="monospace">
        CS Undergraduate
    </text>

    <text x="500" y="380"
        fill="#64748b"
        font-size="13"
        font-family="monospace">
        SPECIALIZATION
    </text>

    <text x="650" y="380"
        fill="#f8fafc"
        font-size="15"
        font-family="monospace">
        Full Stack Development
    </text>

    <text x="500" y="425"
        fill="#64748b"
        font-size="13"
        font-family="monospace">
        TECH STACK
    </text>

    <text x="650" y="425"
        fill="#22d3ee"
        font-size="14"
        font-family="monospace">
        React • PHP • Python
    </text>

    <!-- Statistics panel -->
    <rect x="55" y="500" width="890" height="105"
        rx="12" fill="#0b1c2e"
        stroke="#164e63"/>

    <text x="80" y="530"
        fill="#22d3ee"
        font-size="13"
        font-family="monospace">
        [ GITHUB_STATISTICS ]
    </text>

    <g font-family="monospace" text-anchor="middle">
        <text x="170" y="570" fill="#64748b" font-size="12">REPOSITORIES</text>
        <text x="170" y="592" fill="#f8fafc" font-size="20">{stats.get("repositories", "--")}</text>

        <text x="390" y="570" fill="#64748b" font-size="12">STARS</text>
        <text x="390" y="592" fill="#f8fafc" font-size="20">{stats.get("stars", "--")}</text>

        <text x="610" y="570" fill="#64748b" font-size="12">FOLLOWERS</text>
        <text x="610" y="592" fill="#f8fafc" font-size="20">{stats.get("followers", "--")}</text>

        <text x="830" y="570" fill="#64748b" font-size="12">FOLLOWING</text>
        <text x="830" y="592" fill="#f8fafc" font-size="20">{stats.get("following", "--")}</text>
    </g>

    <!-- Footer -->
    <text x="55" y="630"
        fill="#475569"
        font-size="11"
        font-family="monospace">
        GENERATED: {generated_date}
    </text>

    <text x="945" y="630"
        text-anchor="end"
        fill="#22d3ee"
        font-size="11"
        font-family="monospace">
        [ END OF SESSION ]
    </text>

    </svg>'''

    # Save SVG file
    OUTPUT_FILE.write_text(svg, encoding="utf-8")

    print("Developer dashboard generated successfully!")
    print(f"Output: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_profile()
