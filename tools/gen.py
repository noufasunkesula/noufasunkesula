"""Pixel-art SVGs for the GitHub profile README. Everything is drawn here: a 5x7 bitmap font and pixel sprites.

    python tools/gen.py        # writes assets/*.svg
"""
from __future__ import annotations

import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"

BG, PANEL, LINE, DIM = "#07090C", "#0E1218", "#232A33", "#5B636F"
INK, MUTE = "#ECEEF1", "#8B93A0"
RED, AMBER, GREEN, BLUE, CYAN = "#E35D6A", "#F5B841", "#4CBB6C", "#7FA7D9", "#5CE1E6"

G = {
 "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#", "B": "####.|#...#|#...#|####.|#...#|#...#|####.",
 "C": ".###.|#...#|#....|#....|#....|#...#|.###.", "D": "####.|#...#|#...#|#...#|#...#|#...#|####.",
 "E": "#####|#....|#....|####.|#....|#....|#####", "F": "#####|#....|#....|####.|#....|#....|#....",
 "G": ".###.|#...#|#....|#.###|#...#|#...#|.####", "H": "#...#|#...#|#...#|#####|#...#|#...#|#...#",
 "I": ".###.|..#..|..#..|..#..|..#..|..#..|.###.", "J": "..###|...#.|...#.|...#.|#..#.|#..#.|.##..",
 "K": "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#", "L": "#....|#....|#....|#....|#....|#....|#####",
 "M": "#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#", "N": "#...#|#...#|##..#|#.#.#|#..##|#...#|#...#",
 "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.", "P": "####.|#...#|#...#|####.|#....|#....|#....",
 "Q": ".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#", "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#",
 "S": ".###.|#...#|#....|.###.|....#|#...#|.###.", "T": "#####|..#..|..#..|..#..|..#..|..#..|..#..",
 "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.", "V": "#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
 "W": "#...#|#...#|#...#|#.#.#|#.#.#|#.#.#|.#.#.", "X": "#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
 "Y": "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..", "Z": "#####|....#|...#.|..#..|.#...|#....|#####",
 "0": ".###.|#...#|#..##|#.#.#|##..#|#...#|.###.", "1": "..#..|.##..|..#..|..#..|..#..|..#..|.###.",
 "2": ".###.|#...#|....#|...#.|..#..|.#...|#####", "3": "#####|...#.|..#..|...#.|....#|#...#|.###.",
 "4": "...#.|..##.|.#.#.|#..#.|#####|...#.|...#.", "5": "#####|#....|####.|....#|....#|#...#|.###.",
 "6": "..##.|.#...|#....|####.|#...#|#...#|.###.", "7": "#####|....#|...#.|..#..|.#...|.#...|.#...",
 "8": ".###.|#...#|#...#|.###.|#...#|#...#|.###.", "9": ".###.|#...#|#...#|.####|....#|...#.|.##..",
 ".": ".....|.....|.....|.....|.....|.##..|.##..", ",": ".....|.....|.....|.....|.##..|..#..|.#...",
 ":": ".....|.##..|.##..|.....|.##..|.##..|.....", "/": "....#|...#.|...#.|..#..|.#...|.#...|#....",
 "-": ".....|.....|.....|#####|.....|.....|.....", "_": ".....|.....|.....|.....|.....|.....|#####",
 ">": ".#...|..#..|...#.|....#|...#.|..#..|.#...", "<": "...#.|..#..|.#...|#....|.#...|..#..|...#.",
 "(": "...#.|..#..|.#...|.#...|.#...|..#..|...#.", ")": ".#...|..#..|...#.|...#.|...#.|..#..|.#...",
 "%": "##..#|##..#|...#.|..#..|.#...|#..##|#..##", "+": ".....|..#..|..#..|#####|..#..|..#..|.....",
 "·": ".....|.....|.....|..#..|.....|.....|.....", "'": "..#..|..#..|.#...|.....|.....|.....|.....",
 "!": "..#..|..#..|..#..|..#..|..#..|.....|..#..", "?": ".###.|#...#|....#|...#.|..#..|.....|..#..",
 "#": ".#.#.|.#.#.|#####|.#.#.|#####|.#.#.|.#.#.", "@": ".###.|#...#|#.###|#.#.#|#.###|#....|.####",
 "&": ".##..|#..#.|#.#..|.#...|#.#.#|#..#.|.##.#", "=": ".....|.....|#####|.....|#####|.....|.....",
 "$": "..#..|.####|#.#..|.###.|..#.#|####.|..#..", "|": "..#..|..#..|..#..|..#..|..#..|..#..|..#..",
 "→": ".....|..#..|...#.|#####|...#.|..#..|.....", "~": ".....|.....|.#...|#.#.#|...#.|.....|.....",
 "*": ".....|#.#.#|.###.|#####|.###.|#.#.#|.....", " ": ".....|.....|.....|.....|.....|.....|.....",
}
GLYPH = {k: v.split("|") for k, v in G.items()}


def width(s: str, k: int) -> int:
    return len(s) * 6 * k - k


class SVG:
    def __init__(self, w: int, h: int, bg: str | None = BG):
        self.w, self.h, self.parts, self.css = w, h, [], []
        self.paths: list[tuple[str, str, list[str]]] = []   # painted in order
        if bg:
            self.parts.append(f'<rect width="{w}" height="{h}" fill="{bg}"/>')

    def px(self, x, y, w, h, color, cls=""):
        d = f"M{x} {y}h{w}v{h}h-{w}z"
        if self.paths and self.paths[-1][:2] == (color, cls):
            self.paths[-1][2].append(d)
        else:
            self.paths.append((color, cls, [d]))

    def flush(self):
        for color, cls, d in self.paths:
            c = f' class="{cls}"' if cls else ""
            self.parts.append(f'<path{c} fill="{color}" d="{"".join(d)}"/>')
        self.paths = []

    def text(self, s, x, y, k, color, cls="", shadow=None):
        if shadow:
            self.text(s, x, y + k, k, shadow, cls)
        cx = x
        for ch in s.upper():
            rows = GLYPH.get(ch, GLYPH["?"])
            for r, row in enumerate(rows):
                c = 0
                while c < 5:
                    if row[c] == "#":
                        e = c
                        while e < 5 and row[e] == "#":
                            e += 1
                        self.px(cx + c * k, y + r * k, (e - c) * k, k, color, cls)
                        c = e
                    else:
                        c += 1
            cx += 6 * k
        return cx

    def sprite(self, rows: list[str], x, y, k, pal: dict[str, str], cls=""):
        for r, row in enumerate(rows):
            for c, ch in enumerate(row):
                if ch in pal:
                    self.px(x + c * k, y + r * k, k, k, pal[ch], cls)

    def raw(self, s):
        self.flush()
        self.parts.append(s)

    def save(self, name, title):
        self.flush()
        css = "".join(self.css)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}" shape-rendering="crispEdges" role="img" aria-label="{title}">'
               f"<title>{title}</title><style>{css}</style>{''.join(self.parts)}</svg>")
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(svg, encoding="utf-8")


BLINK = "@keyframes b{0%,49%{opacity:1}50%,100%{opacity:0}}.blink{animation:b 1.1s steps(1) infinite}"
TWINKLE = ("@keyframes t{0%,100%{opacity:.15}50%{opacity:1}}"
           + "".join(f".t{i}{{animation:t {2 + i * .7:.1f}s ease-in-out {i * .4:.1f}s infinite}}" for i in range(6)))
LED = ("@keyframes l{0%,100%{opacity:1}50%{opacity:.2}}"
       + "".join(f".l{i}{{animation:l {0.6 + i * .37:.2f}s steps(1) {i * .23:.2f}s infinite}}" for i in range(6)))

PLANE = ["......##......", ".....####.....", "#...######...#", "##############", "#...######...#",
         ".....####.....", "......##......", ".....####....."]
BATTERY = ["..######..", "##########", "#........#", "#........#", "#........#", "#........#", "#........#",
           "#........#", "#........#", "#........#", "#........#", "##########"]
GPU = ["..#.#.#.#.#.#.#..", ".###############.", "##.............##", ".#.###########.#.", "##.#.........#.##",
       ".#.#.#######.#.#.", "##.#.#.....#.#.##", ".#.#.#.###.#.#.#.", "##.#.#.#.#.#.#.##", ".#.#.#.###.#.#.#.",
       "##.#.#.....#.#.##", ".#.#.#######.#.#.", "##.#.........#.##", ".#.###########.#.", "##.............##",
       ".###############.", "..#.#.#.#.#.#.#.."]
TROPHY = ["#.#######.#", "###########", "#.#######.#", "..#######..", "...#####...", "....###....",
          ".....#.....", "....###....", "...#####..."]


def frame(s: SVG, x, y, w, h, title="", accent=AMBER, k=4):
    s.px(x, y, w, k, LINE)
    s.px(x, y + h - k, w, k, LINE)
    s.px(x, y, k, h, LINE)
    s.px(x + w - k, y, k, h, LINE)
    s.px(x + k, y + k, w - 2 * k, h - 2 * k, PANEL)
    for i, (dx, c) in enumerate(((0, RED), (1, AMBER), (2, GREEN))):
        s.px(x + 16 + dx * 20, y + 16, 12, 12, c)
    if title:
        s.text(title, x + 84, y + 15, 2, DIM)
    s.px(x + k, y + 40, w - 2 * k, k, LINE)


def banner():
    W, H = 1280, 420
    s = SVG(W, H)
    s.css += [BLINK, TWINKLE, LED,
              "@keyframes fly{from{transform:translateX(-120px)}to{transform:translateX(1400px)}}"
              ".fly{animation:fly 16s linear infinite}"]
    rnd = random.Random(7)
    for gx in range(0, W, 32):                         # dot grid
        for gy in range(0, H, 32):
            s.px(gx, gy, 2, 2, "#11161D")
    for i in range(70):                                # stars
        s.px(rnd.randrange(0, W, 4), rnd.randrange(0, 260, 4), 4, 4, rnd.choice([INK, INK, CYAN, AMBER]),
             f"t{i % 6}")
    s.flush()
    # flying plane with contrail
    s.raw('<g class="fly">')
    s.sprite(PLANE, 0, 48, 4, {"#": BLUE})
    for j in range(8):
        s.px(-16 - j * 14, 60, 8, 4, "#2B3A4F")
    s.raw("</g>")
    # GPU chip, top right
    s.sprite(GPU, 1076, 44, 8, {"#": "#2A2F36"})
    s.px(1076 + 6 * 8, 44 + 7 * 8, 5 * 8, 3 * 8, CYAN, "t2")
    s.px(1076 + 7 * 8, 44 + 8 * 8, 3 * 8, 8, BG)
    # name
    s.text("NOUFA SUNKESULA", 64, 92, 8, INK, shadow=RED)
    s.text("CLOUD · AI SYSTEMS · OPERATIONS RESEARCH", 66, 178, 3, AMBER)
    x = s.text("> I BUILD SYSTEMS THAT DECIDE UNDER PRESSURE", 66, 220, 3, GREEN)
    s.px(x + 4, 220, 15, 21, GREEN, "blink")
    # server-rack skyline
    x = 0
    while x < W:
        w = rnd.choice([56, 64, 72, 88])
        h = rnd.choice([72, 96, 112, 128])
        top = H - h
        s.px(x, top, w - 8, h, "#0F141B")
        s.px(x, top, w - 8, 4, "#1E2630")
        for yy in range(top + 16, H - 8, 16):
            s.px(x + 8, yy, w - 24, 4, "#161C24")
            if rnd.random() < .7:
                s.px(x + w - 20, yy, 4, 4, rnd.choice([GREEN, GREEN, AMBER, RED, CYAN]), f"l{rnd.randrange(6)}")
        x += w
    s.px(0, H - 4, W, 4, "#1E2630")
    s.save("banner.svg", "Noufa Sunkesula: cloud, AI systems, operations research")


def header(n, label, name):
    s = SVG(1280, 72, bg=None)
    s.css.append(BLINK)
    x = s.text(f"{n:02d}", 0, 18, 5, AMBER)
    x = s.text("//", x + 18, 18, 5, DIM)
    x = s.text(label, x + 18, 18, 5, INK)
    for xx in range(x + 30, 1240, 16):
        s.px(xx, 34, 8, 4, LINE)
    s.px(1252, 28, 16, 16, AMBER, "blink")
    s.save(name, label)


def whoami():
    W, H = 1280, 360
    s = SVG(W, H, bg=None)
    s.css.append(BLINK)
    frame(s, 0, 0, W, H, "NOUFA@CLOUD: ~")
    lines = [("$ WHOAMI", GREEN), ("NOUFA SUNKESULA · CLOUD + AI SYSTEMS ENGINEER · INDIA", INK),
             ("$ CAT FOCUS.TXT", GREEN), ("OPTIMISATION (MILP, CP-SAT) + LLMS + SERVERLESS AWS", INK),
             ("SHIPPED END TO END: DATA → MODEL → INFRA → CI → DEMO", INK),
             ("$ LS ./SHIPPED", GREEN), ("AIRLINE-DISRUPTION-RECOVERY   BATTERY-FLEET-TRADING", AMBER)]
    n = len(lines) + 1
    s.css.append("@keyframes in{to{opacity:1}}.r{opacity:0;animation:in .01s steps(1) forwards}"
                 + "".join(f".r{i}{{animation-delay:{0.3 + i * 0.45:.2f}s}}" for i in range(n)))
    for i, (t, c) in enumerate(lines):
        s.raw(f'<g class="r r{i}">')
        s.text(t, 40, 68 + i * 38, 3, c)
        s.raw("</g>")
    y = 68 + len(lines) * 38
    s.raw(f'<g class="r r{len(lines)}">')
    x = s.text("$", 40, y, 3, GREEN)
    s.px(x + 12, y, 15, 21, GREEN, "blink")
    s.raw("</g>")
    s.save("whoami.svg", "whoami: Noufa Sunkesula, cloud and AI systems engineer")


def card(fname, name, title, sub, metrics, chips, icon, status, accent, alt):
    W, H = 640, 420
    s = SVG(W, H, bg=None)
    s.css += [BLINK, "@keyframes ch{0%{height:0}80%,100%{height:72px}}.chg{animation:ch 3s steps(9) infinite}"]
    frame(s, 0, 0, W, H, name)
    icon(s)
    s.text(title[0], 120, 70, 3, INK)
    s.text(title[1], 120, 100, 3, INK)
    for i, t in enumerate(sub):
        s.text(t, 32, 150 + i * 22, 2, MUTE)
    for i, (big, lab, col) in enumerate(metrics):
        x = 32 + i * 200
        s.text(big, x, 222, 5, col)
        s.text(lab, x, 268, 2, DIM)
    x, y = 32, 314
    for c in chips:
        w = width(c, 2) + 20
        if x + w > W - 28:
            x, y = 32, y + 34
        s.px(x, y, w, 26, "#151B23")
        s.px(x, y, 4, 26, accent)
        s.text(c, x + 12, y + 6, 2, MUTE)
        x += w + 10
    s.px(32, H - 30, 10, 10, GREEN, "blink")
    s.text(status, 52, H - 32, 2, GREEN)
    s.save(fname, alt)


def plane_icon(s):
    s.sprite(PLANE, 36, 74, 5, {"#": AMBER})


def battery_icon(s):
    s.sprite(BATTERY, 46, 58, 6, {"#": GREEN})
    s.raw(f'<g transform="translate(58 118) scale(1 -1)"><rect class="chg" x="0" y="-12" width="36" height="72" fill="{GREEN}" opacity=".55"/></g>')


def gpu_strip():
    W, H = 1280, 190
    s = SVG(W, H, bg=None)
    s.css += [BLINK, "@keyframes ld{0%{width:0}85%,100%{width:744px}}.ld{animation:ld 6s steps(31) infinite}"]
    frame(s, 0, 0, W, H, "NEXT_BUILD.EXE")
    s.sprite(GPU, 40, 60, 6, {"#": CYAN})
    x = s.text("NEXT BUILD // GPU", 180, 64, 4, INK)
    s.text("NVIDIA GPU QUOTA UNLOCKED. SOMETHING BIG IS COMPILING", 180, 104, 2, MUTE)
    s.px(180, 138, 760, 24, "#151B23")
    s.raw(f'<rect class="ld" x="188" y="144" width="0" height="12" fill="{CYAN}"/>')
    s.text("LOADING", 964, 140, 3, CYAN, "blink")
    s.save("next-build.svg", "Next build: a GPU project, in progress")


def stack():
    W, H = 1280, 250
    s = SVG(W, H, bg=None)
    frame(s, 0, 0, W, H, "STACK.CFG")
    rows = [("CLOUD", BLUE, ["AWS", "TERRAFORM", "KUBERNETES", "DOCKER", "GITHUB ACTIONS", "STEP FUNCTIONS"]),
            ("AI + OR", AMBER, ["PYTHON", "AMAZON BEDROCK", "OR-TOOLS CP-SAT", "HIGHS MILP", "PANDAS"]),
            ("SECURE", RED, ["IAM", "OIDC", "CHECKOV", "TRIVY", "GITLEAKS", "SONARQUBE"])]
    for i, (lab, col, items) in enumerate(rows):
        y = 72 + i * 56
        s.text(lab, 32, y + 8, 3, col)
        x = 220
        for it in items:
            w = width(it, 2) + 24
            s.px(x, y, w, 32, "#151B23")
            s.px(x, y + 28, w, 4, col)
            s.text(it, x + 12, y + 9, 2, INK)
            x += w + 12
    s.save("stack.svg", "Stack: AWS, Terraform, Kubernetes, Python, Bedrock, OR-Tools, HiGHS, security tooling")


def achievements():
    W, H = 1280, 230
    s = SVG(W, H, bg=None)
    s.css.append(TWINKLE)
    frame(s, 0, 0, W, H, "ACHIEVEMENTS.LOG")
    s.sprite(TROPHY, 40, 74, 10, {"#": AMBER})
    s.text("ACHIEVEMENTS UNLOCKED", 180, 66, 4, INK)
    items = ["GOOGLE CYBERSECURITY PROFESSIONAL CERTIFICATE", "AWS KNOWLEDGE: AMAZON EKS · SECURITY CHAMPION",
             "KUBERNETES OPERATORS (INTERMEDIATE + ADVANCED)", "+ MORE ON CREDLY  →"]
    for i, t in enumerate(items):
        y = 110 + i * 26
        s.px(180, y + 2, 10, 10, AMBER if i < 3 else GREEN, f"t{i}")
        s.text(t, 204, y, 2, MUTE if i < 3 else GREEN)
    s.save("achievements.svg", "Achievements: Google Cybersecurity, AWS EKS, AWS Security Champion, Kubernetes; more on Credly")


def button(name, label, col):
    s = SVG(300, 72, bg=None)
    s.px(0, 0, 300, 72, col)
    s.px(4, 4, 292, 64, PANEL)
    s.px(8, 60, 288, 8, "#151B23")
    w = width(label, 3)
    s.text(label, (300 - w) // 2, 26, 3, col)
    s.save(name, label)


def footer():
    W, H = 1280, 120
    s = SVG(W, H, bg=None)
    s.css += [BLINK, LED]
    rnd = random.Random(3)
    x = 0
    while x < W:
        w = rnd.choice([40, 48, 56])
        h = rnd.choice([24, 32, 40])
        s.px(x, H - h, w - 6, h, "#0F141B")
        s.px(x + w - 18, H - h + 8, 4, 4, rnd.choice([GREEN, AMBER, CYAN]), f"l{rnd.randrange(6)}")
        x += w
    t = "THANKS FOR VISITING · EOF"
    x = s.text(t, (W - width(t, 3)) // 2, 20, 3, DIM)
    s.px(x + 4, 20, 15, 21, AMBER, "blink")
    s.save("footer.svg", "Thanks for visiting")


if __name__ == "__main__":
    banner()
    header(1, "WHOAMI", "h-whoami.svg")
    header(2, "SHIPPED", "h-shipped.svg")
    header(3, "STACK", "h-stack.svg")
    header(4, "ACHIEVEMENTS", "h-achievements.svg")
    header(5, "CONNECT", "h-connect.svg")
    whoami()
    card("card-airline.svg", "P3_AIRLINE.EXE", ("AIRLINE DISRUPTION", "RECOVERY"),
         ["RE-PLANS A WHOLE AIRLINE EVERY HOUR.", "REPLAYED ON THE REAL JAN 2026 STORM."],
         [("97%", "ON TIME", GREEN), ("$197M", "LESS DISRUPTION", AMBER), ("6S", "FULL RE-PLAN", CYAN)],
         ["MILP", "CP-SAT", "BEDROCK NOVA", "STEP FUNCTIONS", "TERRAFORM"], plane_icon,
         "LIVE · V2: CREW HOTELS", AMBER,
         "Airline disruption recovery: 97% on time, $197M less disruption cost, 6 s re-plan")
    card("card-battery.svg", "P2_BATTERY.EXE", ("BATTERY FLEET", "TRADING"),
         ["290 MW VIRTUAL POWER PLANT.", "245 DAYS OF REAL GB MARKET DATA."],
         [("+23%", "VS BASELINE", GREEN), ("67%", "OF PERFECT", AMBER), ("20S", "DECISION LOOP", CYAN)],
         ["QUANTILE FORECAST", "FLEET MILP", "RISK GATE", "MQTT TWINS", "SERVERLESS"], battery_icon,
         "LIVE · OPEN SOURCE", GREEN,
         "Battery fleet trading: +23% vs baseline, 67% of perfect foresight, 20 s decision loop")
    gpu_strip()
    stack()
    achievements()
    button("btn-email.svg", "EMAIL", AMBER)
    button("btn-linkedin.svg", "LINKEDIN", BLUE)
    button("btn-credly.svg", "CREDLY", GREEN)
    footer()
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs")
