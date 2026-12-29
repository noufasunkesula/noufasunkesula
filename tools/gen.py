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
 "[": ".###.|.#...|.#...|.#...|.#...|.#...|.###.", "]": ".###.|...#.|...#.|...#.|...#.|...#.|.###.",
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
    s.text("PLATFORM · SRE · DEVSECOPS · CLOUD + AI", 66, 178, 3, AMBER)
    x = s.text("> I BUILD PLATFORMS THAT STAY UP UNDER PRESSURE", 66, 220, 3, GREEN)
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
    s.save("banner.svg", "Noufa Sunkesula: platform, SRE, DevSecOps, cloud and AI")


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
    lines = [("$ WHOAMI", GREEN), ("NOUFA SUNKESULA · DEVOPS + PLATFORM ENGINEER · INDIA", INK),
             ("$ CAT FOCUS.TXT", GREEN), ("INTERNAL PLATFORMS · CI/CD · OBSERVABILITY · DEVSECOPS", INK),
             ("AWS + GCP · AUTOMATED, OBSERVABLE AND SECURE BY DEFAULT", INK),
             ("$ UPTIME", GREEN), ("1+ YEAR RUNNING PRODUCTION INFRA FOR AI PLATFORMS", AMBER)]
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
    s.save("whoami.svg", "whoami: Noufa Sunkesula, DevOps and platform engineer: CI/CD, observability, DevSecOps on AWS and GCP")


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


def stack():
    rows = [("CLOUD", INK, ["AWS", "GCP", "EKS", "EVENTBRIDGE", "ORGANIZATIONS + SCP", "IAM"]),
            ("CI/CD", AMBER, ["GITHUB ACTIONS", "OIDC", "JENKINS", "ARGOCD", "PYTHON", "BASH"]),
            ("RUNTIME", BLUE, ["KUBERNETES", "DOCKER", "ECS", "GKE", "KNATIVE", "LAMBDA"]),
            ("IAC", CYAN, ["TERRAFORM", "KUSTOMIZE", "ANSIBLE", "TFLINT", "TFSEC"]),
            ("OBSERVE", GREEN, ["PROMETHEUS", "GRAFANA", "LOKI", "CLOUDWATCH", "DCGM"]),
            ("SECURE", RED, ["SEMGREP", "GITLEAKS", "TRIVY", "SONARQUBE", "OPA GATEKEEPER", "KYVERNO"]),
            ("DATA", MUTE, ["POSTGRESQL", "VALKEY", "REDIS"])]
    W, H = 1280, 72 + len(rows) * 52 + 16
    s = SVG(W, H, bg=None)
    frame(s, 0, 0, W, H, "STACK.CFG")
    for i, (lab, col, items) in enumerate(rows):
        y = 64 + i * 52
        s.text(lab, 32, y + 8, 3, col)
        x = 220
        for it in items:
            w = width(it, 2) + 24
            s.px(x, y, w, 32, "#151B23")
            s.px(x, y + 28, w, 4, col)
            s.text(it, x + 12, y + 9, 2, INK)
            x += w + 12
    s.save("stack.svg", "Stack: AWS, GCP, GitHub Actions, Jenkins, ArgoCD, Kubernetes, Docker, ECS, GKE, Terraform, "
           "Kustomize, Ansible, Prometheus, Grafana, Loki, Semgrep, Gitleaks, Trivy, SonarQube, OPA Gatekeeper, "
           "Kyverno, PostgreSQL, Valkey")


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


SHIELD = ["...#####...", ".#########.", "###########", "########o##", "#######o###", "#o####o####",
          "##o##o#####", ".##oo#####.", "..#######..", "...#####...", "....###....", ".....#....."]


def gpu_icon(s):
    s.sprite(GPU, 36, 62, 4, {"#": CYAN})


def shield_icon(s):
    s.sprite(SHIELD, 40, 60, 6, {"#": RED, "o": INK})


def impact():
    W, H = 1280, 356
    s = SVG(W, H, bg=None)
    s.css += [BLINK, LED]
    frame(s, 0, 0, W, H, "PROD_IMPACT.DASH")
    t = "ALL SYSTEMS OPERATIONAL"
    x0 = W - 32 - width(t, 2)
    s.px(x0 - 20, 16, 10, 10, GREEN, "blink")
    s.text(t, x0, 15, 2, GREEN)
    tiles = [("~$26K", "PER YEAR IN AWS SAVINGS", GREEN), ("-45%", "CI COMPUTE COST", CYAN),
             ("25+", "PROD READINESS GAPS CLOSED", AMBER), ("<60S", "SECURITY AUTO-REMEDIATION", RED),
             ("656K", "BILLING ROWS ANALYSED", BLUE), ("5", "INSTALL TOPOLOGIES SHIPPED", AMBER)]
    rnd = random.Random(11)
    for i, (big, lab, col) in enumerate(tiles):
        x, y = 32 + (i % 3) * 408, 64 + (i // 3) * 140
        s.px(x, y, 392, 124, "#121820")
        s.px(x, y, 392, 4, col)
        s.text(big, x + 20, y + 24, 6, col)
        s.text(lab, x + 20, y + 92, 2, MUTE)
        h = 10
        for j in range(12):                        # sparkline
            h = max(6, min(44, h + rnd.choice([-4, 0, 4, 6, 8])))
            last = j == 11
            s.px(x + 288 + j * 8, y + 76 - h, 6, h, col if last else LINE, f"l{i % 6}" if last else "")
    s.save("impact.svg", "Impact: about $26K a year in AWS savings, 45% lower CI compute cost, 25+ production "
           "readiness gaps closed, security auto-remediation under 60 s, 656K billing rows analysed, "
           "5 install topologies shipped")


TYPE_COL = {"FEAT": GREEN, "PERF": CYAN, "SEC": RED, "FIX": AMBER, "OPS": BLUE}


def prodlog(fname, window, company, role, dates, commits, alt):
    W = 1280
    H = 128 + len(commits) * 28 + 20
    s = SVG(W, H, bg=None)
    s.css.append(BLINK)
    frame(s, 0, 0, W, H, window)
    x = s.text("$ GIT LOG --ONELINE PROD", 32, 60, 3, GREEN)
    s.text(dates, W - 32 - width(dates, 2), 64, 2, DIM)
    x = s.text(company, 32, 96, 3, AMBER)
    s.text("· " + role, x + 18, 100, 2, MUTE)
    import hashlib
    for i, (typ, scope, msg) in enumerate(commits):
        y = 138 + i * 28
        h = hashlib.sha1(msg.encode()).hexdigest()[:7].upper()
        s.text(h, 32, y, 2, DIM)
        tag = f"{typ}({scope})"
        s.text(tag, 132, y, 2, TYPE_COL[typ])
        s.text(msg, 380, y, 2, INK)
    s.save(fname, alt)


POD = ["..######..", ".#......#.", "#.######.#", "#.#....#.#", "#.#.##.#.#", "#.#.##.#.#", "#.#....#.#",
       "#.######.#", ".#......#.", "..######.."]
REASON = {"FEAT": ("SHIPPED", GREEN), "PERF": ("OPTIMIZED", CYAN), "SEC": ("HARDENED", RED),
          "FIX": ("REPAIRED", AMBER), "OPS": ("DEPLOYED", BLUE)}


def kget(roles):
    W, H = 1280, 96 + len(roles) * 40 + 40
    s = SVG(W, H, bg=None)
    s.css += [BLINK, LED]
    frame(s, 0, 0, W, H, "WORK EXPERIENCE · AS A KUBERNETES CLUSTER")
    x = s.text("$ KUBECTL GET ROLES -N NOUFA -O WIDE", 32, 56, 3, GREEN)
    cols = [32, 256, 496, 600, 760, 1000]
    for c, h in zip(cols, ["NAME", "STATUS", "AGE", "RESTARTS", "ROLE", "HIGHLIGHT"], strict=True):
        s.text(h, c, 100, 2, DIM)
    for i, (name, status, col, age, role, sig) in enumerate(roles):
        y = 134 + i * 40
        s.text(name, cols[0], y, 2, INK)
        s.px(cols[1], y + 1, 12, 12, col, "blink" if status == "RUNNING" else "")
        s.text(status, cols[1] + 22, y, 2, col)
        s.text(age, cols[2], y, 2, INK)
        s.text("0", cols[3], y, 2, GREEN)
        s.text(role, cols[4], y, 2, MUTE)
        s.text(sig, cols[5], y, 2, AMBER)
    s.save("k-get.svg", "kubectl get roles: Forage AI running, Rival.io completed, zero restarts")


def kdescribe(fname, name, title, ns, labels, dates, commits, accent, alt):
    W = 1280
    H = 252 + len(commits) * 30 + 24
    s = SVG(W, H, bg=None)
    s.css += [BLINK, "@keyframes ev{to{opacity:1}}.ev{opacity:0;animation:ev .01s steps(1) forwards}"
              + "".join(f".ev{i}{{animation-delay:{0.4 + i * 0.35:.2f}s}}" for i in range(len(commits)))]
    frame(s, 0, 0, W, H, title)
    s.sprite(POD, W - 32 - 60, 60, 6, {"#": accent})
    s.text(f"$ KUBECTL DESCRIBE ROLE {name}", 32, 56, 3, GREEN)
    kv = [("ROLE:", "DEVOPS ENGINEER", AMBER), ("NAMESPACE:", ns, INK), ("LABELS:", labels, CYAN),
          ("WINDOW:", dates, MUTE)]
    for i, (k, v, c) in enumerate(kv):
        y = 100 + i * 28
        s.text(k, 32, y, 2, DIM)
        s.text(v, 200, y, 2, c)
    s.text("EVENTS:", 32, 216, 2, DIM)
    s.text("TYPE", 64, 240, 2, DIM)
    s.text("REASON", 176, 240, 2, DIM)
    s.text("MESSAGE", 340, 240, 2, DIM)
    for i, (typ, scope, msg) in enumerate(commits):
        y = 270 + i * 30
        reason, col = REASON[typ]
        s.raw(f'<g class="ev ev{i}">')
        s.text("NORMAL", 64, y, 2, MUTE)
        s.text(reason, 176, y, 2, col)
        s.text(msg, 340, y, 2, INK)
        s.raw("</g>")
    s.save(fname, alt)


def job(fname, company, status, current, role_line, summary, stats, bullets, tags, accent, alt):
    W = 1280
    H = 300 + len(bullets) * 30 + 86
    s = SVG(W, H, bg=None)
    s.css += [BLINK, "@keyframes pulse{0%,100%{opacity:.25}50%{opacity:1}}.pulse{animation:pulse 2.4s ease-in-out infinite}"]
    frame(s, 0, 0, W, H, company + " · " + ("CURRENT ROLE" if current else "PREVIOUS ROLE"))
    for yy in range(96, H - 24, 16):                       # timeline rail
        s.px(46, yy, 4, 8, LINE)
    scol = GREEN if current else BLUE
    s.px(36, 58, 24, 24, scol, "pulse" if current else "")
    s.px(42, 64, 12, 12, PANEL)
    s.px(45, 67, 6, 6, scol, "blink" if current else "")
    s.text(company, 84, 56, 5, INK)
    w = width(status, 2) + 44
    s.px(W - 32 - w, 60, w, 30, scol)
    s.px(W - 30 - w, 62, w - 4, 26, PANEL)
    s.px(W - 20 - w, 70, 10, 10, scol, "blink" if current else "")
    s.text(status, W - 32 - w + 30, 69, 2, scol)
    s.text(role_line, 84, 106, 3, AMBER)
    s.text(summary, 84, 146, 2, MUTE)
    for i, (big, lab, col) in enumerate(stats):
        x = 84 + i * 392
        s.px(x, 182, 372, 96, "#121820")
        s.px(x, 182, 4, 96, col)
        s.text(big, x + 24, 200, 5, col)
        s.text(lab, x + 24, 248, 2, MUTE)
    for i, (txt, col) in enumerate(bullets):
        y = 304 + i * 30
        s.px(84, y + 2, 10, 10, col)
        s.text(txt, 108, y, 2, INK)
    x, y = 84, 304 + len(bullets) * 30 + 22
    for t in tags:
        w = width(t, 2) + 24
        s.px(x, y, w, 30, "#151B23")
        s.px(x, y + 26, w, 4, accent)
        s.text(t, x + 12, y + 8, 2, MUTE)
        x += w + 10
    s.save(fname, alt)


TOPO = {
    "ALL": ["##########", "#aaaaaaaa#", "#aaaaaaaa#", "##########", "#bbbbbbbb#", "#bbbbbbbb#", "##########",
            "#cccccccc#", "#cccccccc#", "##########"],
    "DATA": ["..######..", "##......##", "#.######.#", "#........#", "#.######.#", "#........#", "#.######.#",
             "#........#", "##......##", "..######.."],
    "EDGE": ["......####", ".....#....", "....#.....", "#####.####", "....#.....", ".....#....", "......####",
             "..........", "..........", ".........."],
    "NODE": POD,
    "APP": ["##########", "#.#.#....#", "##########", "#........#", "#.####...#", "#........#", "#.######.#",
            "#........#", "##########", ".........."],
}


def installer():
    W, H = 1280, 760
    s = SVG(W, H, bg=None)
    steps = [("T-06", "PREFLIGHT", "OS, PORTS, DISK + MEMORY CHECKED"),
             ("T-05", "VERIFY", "EVERY ARTIFACT: SHA-256 + GPG SIGNED"),
             ("T-04", "SECRETS", "CREDENTIALS AUTO-GENERATED, TLS ON"),
             ("T-03", "DATA TIER", "DATABASES UP, HARDENED, PERSISTENT"),
             ("T-02", "SERVICES", "ROUTING, COMPUTE, WEB + API WIRED"),
             ("T-01", "HEALTH", "END-TO-END CHECKS: ALL GREEN"),
             ("T-00", "LIFTOFF", "PLATFORM ONLINE")]
    css = [BLINK]
    n = len(steps)
    for i in range(n):
        p = 6 + i * 11
        css.append(f"@keyframes on{i}{{0%,{p}%{{opacity:0}}{p + .1}%,90%{{opacity:1}}90.1%,100%{{opacity:0}}}}"
                   f".on{i}{{opacity:0;animation:on{i} 10s steps(1) infinite}}")
    s.css += css
    frame(s, 0, 0, W, H, "MISSION CONTROL · SELF-HOSTED INSTALLER")
    pill = "BUILT AT RIVAL.IO"
    w = width(pill, 2) + 24
    s.px(W - 32 - w, 8, w, 26, AMBER)
    s.px(W - 30 - w, 10, w - 4, 22, PANEL)
    s.text(pill, W - 20 - w, 14, 2, AMBER)
    s.text("ONE COMMAND. A WHOLE AI PLATFORM. YOUR MACHINES.", 32, 62, 4, INK)
    lines = ["THE INSTALLER DROPS A COMPLETE AI PLATFORM ONTO YOUR OWN SERVERS, AS ONE SELF-CONTAINED BOX",
             "OR SPLIT ACROSS A FLEET. IT WORKS ONLINE OR FULLY AIR-GAPPED, FOR TEAMS THAT CAN'T USE PUBLIC",
             "CLOUD: BANKS, HOSPITALS, GOVERNMENT. FROM A BARE SERVER TO A RUNNING PLATFORM, NO HAND-HOLDING."]
    for i, t in enumerate(lines):
        s.text(t, 32, 110 + i * 24, 2, MUTE)
    # launch sequence board
    s.text("LAUNCH SEQUENCE", 32, 200, 3, AMBER)
    s.text("$ CURL -FSSL .../INSTALL.SH | BASH", 344, 204, 2, GREEN)
    for i, (t, name, desc) in enumerate(steps):
        y = 240 + i * 40
        last = i == n - 1
        s.px(32, y - 8, 744, 34, "#121820")
        s.text(t, 48, y, 2, DIM)
        s.px(116, y - 1, 16, 16, LINE)
        s.text(name, 148, y, 2, INK if not last else GREEN)
        s.text(desc, 296, y, 2, MUTE if not last else GREEN)
        s.raw(f'<g class="on{i}">')
        s.px(116, y - 1, 16, 16, GREEN)
        if not last:
            s.text("GO", 744, y, 2, GREEN)
        else:
            s.px(32, y - 8, 6, 34, GREEN)
            s.text("ONLINE", 700, y, 2, GREEN, "blink")
        s.raw("</g>")
    # modes
    for j, (title, col, items) in enumerate([
            ("CONNECTED", CYAN, ["PULLS THE LATEST SIGNED RELEASE", "INSTALL TO RUNNING IN MINUTES", "UPDATES IN ONE COMMAND"]),
            ("AIR-GAPPED", AMBER, ["OFFLINE BUNDLE, ZERO INTERNET", "VERIFIED BEFORE ANYTHING RUNS", "SBOM FOR EVERY COMPONENT"])]):
        x, y = 808, 192 + j * 152
        s.px(x, y, 440, 136, "#121820")
        s.px(x, y, 440, 4, col)
        s.text(title, x + 20, y + 20, 3, col)
        for k, it in enumerate(items):
            s.px(x + 20, y + 62 + k * 24, 8, 8, col)
            s.text(it, x + 40, y + 58 + k * 24, 2, INK)
    # topologies
    s.px(32, 534, W - 64, 4, LINE)
    s.text("5 DEPLOYMENT TOPOLOGIES", 32, 556, 3, AMBER)
    s.text("UBUNTU · RHEL · DEBIAN", W - 32 - width("UBUNTU · RHEL · DEBIAN", 2), 560, 2, DIM)
    topo = [("ALL", "ALL-IN-ONE", "EVALS + SMALL PROD", {"#": INK, "a": BLUE, "b": CYAN, "c": GREEN}),
            ("DATA", "DATA TIER", "DATABASES ONLY", {"#": BLUE}),
            ("EDGE", "EDGE ROUTER", "TRAFFIC + TLS", {"#": CYAN}),
            ("NODE", "COMPUTE NODE", "ADD CPU / GPU", {"#": GREEN}),
            ("APP", "APP + API TIER", "PORTAL, API, SSO", {"#": AMBER})]
    cw = (W - 64) // 5
    for i, (key, lab, sub, pal) in enumerate(topo):
        cx = 32 + i * cw + cw // 2
        s.sprite(TOPO[key], cx - 30, 600, 6, pal)
        s.text(lab, cx - width(lab, 2) // 2, 676, 2, INK)
        s.text(sub, cx - width(sub, 2) // 2, 700, 2, DIM)
    s.save("installer.svg", "Self-hosted platform installer built at Rival.io: one command installs a complete AI "
           "platform on your own servers, as one box or across a fleet, online or fully air-gapped; signed and "
           "verified artifacts, SBOM, preflight and end-to-end health checks; 5 deployment topologies")


if __name__ == "__main__":
    for f in OUT.glob("*.svg"):
        f.unlink()
    banner()
    for i, (lab, fn) in enumerate([("WHOAMI", "h-whoami"), ("IMPACT", "h-impact"), ("WORK EXPERIENCE", "h-prod"),
                                   ("FEATURED BUILD", "h-featured"), ("BUILDS", "h-builds"), ("STACK", "h-stack"),
                                   ("ACHIEVEMENTS", "h-achievements"), ("CONNECT", "h-connect")], 1):
        header(i, lab, fn + ".svg")
    whoami()
    impact()
    FORAGE = [
        ("FEAT", "PLATFORM", "LAMBDA OR POSTGRESQL FROM ONE CONFIG FILE + A PR · 5 DBS LIVE"),
        ("FEAT", "CI", "REUSABLE ACTIONS TEMPLATES · OIDC, PILOT RELEASES, ROLLBACK"),
        ("FEAT", "GOVERN", "TAG COMPLIANCE ALERTS · CLOUDTRAIL + 11 EVENTBRIDGE RULES"),
        ("SEC", "POLICY", "ORG-WIDE SCP + TAG POLICY · BREAK-GLASS · STOP UNTAGGED @24H"),
        ("PERF", "COST", "575 RESOURCES AUDITED + RI PLAN · ~$26K/YR SAVED"),
        ("PERF", "CI", "SELF-HEALING SPOT RUNNERS · -45% COMPUTE, ZERO-OUTAGE CUTOVER"),
        ("SEC", "IAM", "AUDIT: 63 PRIVILEGED USERS, 59 STALE KEYS · LEAST PRIVILEGE"),
        ("OPS", "DEPLOY", "8+ APPS TO AWS WITH HTTPS + CI/CD · WINDOWS → LINUX MIGRATION"),
    ]
    RIVAL = [
        ("FEAT", "CI", "CI/CD FROM ZERO ACROSS 4+ REPOS FOR A US AI PLATFORM"),
        ("FEAT", "GCP", "MIG DEPLOYS · VM IMAGES → CONTAINERS → GCS ARTIFACTS"),
        ("FIX", "K8S", "25+ PROD READINESS GAPS · OVERLAYS, WORKLOAD ID, AUTO-ROLLBACK"),
        ("FEAT", "OBS", "GKE MANAGED PROMETHEUS · 9 ALERTS: CRASHLOOP, MEM, 5XX, QUEUE"),
        ("SEC", "RELEASE", "SAST, SECRETS, IAC SCANS + TERRAFORM POLICY ON EVERY RUN"),
        ("SEC", "K8S", "PROBES, ANTI-AFFINITY, OPA GATEKEEPER: REGISTRY, LIMITS, NON-ROOT"),
        ("FEAT", "INSTALL", "SELF-HOSTED INSTALLER · 5 TOPOLOGIES INCL. AIR-GAPPED"),
        ("SEC", "DATA", "POSTGRESQL + VALKEY: TLS, AUTH, PERSISTENCE TUNING"),
    ]
    kget([("FORAGE-AI", "RUNNING", GREEN, "6MO", "DEVOPS ENGINEER", "~$26K/YR SAVED"),
          ("RIVAL-IO", "COMPLETED", BLUE, "7MO", "DEVOPS ENGINEER", "CI/CD FROM ZERO")])
    kdescribe("k-forage.svg", "FORAGE-AI", "FORAGE AI · DEVOPS ENGINEER · JUL 2026 → NOW", "AWS · INTERNAL PLATFORM", "PLATFORM, CI/CD, FINOPS, GOVERNANCE",
              "JUL 2026 → NOW", FORAGE, GREEN,
              "Forage AI, DevOps engineer: self-service platform, reusable CI templates with OIDC, tag governance, "
              "$26K a year saved, 45% lower CI compute, IAM audit, 8+ apps deployed")
    kdescribe("k-rival.svg", "RIVAL-IO", "RIVAL.IO · CORTEXONE · DEVOPS ENGINEER · DEC 2025 → JUN 2026", "GCP + GKE · CORTEXONE AI PLATFORM", "CI/CD, OBSERVABILITY, DEVSECOPS",
              "DEC 2025 → JUN 2026", RIVAL, BLUE,
              "Rival.io CortexOne, DevOps engineer: CI/CD from zero, GCP deploys, 25+ readiness gaps closed, "
              "GKE Prometheus alerting, DevSecOps on every release, OPA Gatekeeper, self-hosted installer")
    prodlog("prod-forage.svg", "PROD@FORAGE-AI", "FORAGE AI", "DEVOPS ENGINEER", "JUL 2026 → NOW", [
        ("FEAT", "PLATFORM", "LAMBDA OR POSTGRESQL FROM ONE CONFIG FILE + A PR · 5 DBS LIVE"),
        ("FEAT", "CI", "REUSABLE ACTIONS TEMPLATES · OIDC, PILOT RELEASES, ROLLBACK"),
        ("FEAT", "GOVERN", "TAG COMPLIANCE ALERTS · CLOUDTRAIL + 11 EVENTBRIDGE RULES"),
        ("SEC", "POLICY", "ORG-WIDE SCP + TAG POLICY · BREAK-GLASS · STOP UNTAGGED @24H"),
        ("PERF", "COST", "575 RESOURCES AUDITED + RI PLAN · ~$26K/YR SAVED"),
        ("PERF", "CI", "SELF-HEALING SPOT RUNNERS · -45% COMPUTE, ZERO-OUTAGE CUTOVER"),
        ("SEC", "IAM", "AUDIT: 63 PRIVILEGED USERS, 59 STALE KEYS · LEAST PRIVILEGE"),
        ("OPS", "DEPLOY", "8+ APPS TO AWS WITH HTTPS + CI/CD · WINDOWS → LINUX MIGRATION"),
    ], "Forage AI, DevOps engineer: self-service platform, reusable CI templates with OIDC, tag governance, "
       "$26K a year saved, 45% lower CI compute, IAM audit, 8+ apps deployed")
    prodlog("prod-rival.svg", "PROD@RIVAL-IO", "RIVAL.IO · CORTEXONE", "DEVOPS ENGINEER", "DEC 2025 → JUN 2026", [
        ("FEAT", "CI", "CI/CD FROM ZERO ACROSS 4+ REPOS FOR A US AI PLATFORM"),
        ("FEAT", "GCP", "MIG DEPLOYS · VM IMAGES → CONTAINERS → GCS ARTIFACTS"),
        ("FIX", "K8S", "25+ PROD READINESS GAPS · OVERLAYS, WORKLOAD ID, AUTO-ROLLBACK"),
        ("FEAT", "OBS", "GKE MANAGED PROMETHEUS · 9 ALERTS: CRASHLOOP, MEM, 5XX, QUEUE"),
        ("SEC", "RELEASE", "SAST, SECRETS, IAC SCANS + TERRAFORM POLICY ON EVERY RUN"),
        ("SEC", "K8S", "PROBES, ANTI-AFFINITY, OPA GATEKEEPER: REGISTRY, LIMITS, NON-ROOT"),
        ("FEAT", "INSTALL", "SELF-HOSTED INSTALLER · 5 TOPOLOGIES INCL. AIR-GAPPED"),
        ("SEC", "DATA", "POSTGRESQL + VALKEY: TLS, AUTH, PERSISTENCE TUNING"),
    ], "Rival.io CortexOne, DevOps engineer: CI/CD from zero, GCP deploys, 25+ readiness gaps closed, "
       "GKE Prometheus alerting, DevSecOps on every release, OPA Gatekeeper, self-hosted installer")
    job("job-forage.svg", "FORAGE AI", "CURRENT ROLE", True, "DEVOPS ENGINEER · JUL 2026 - PRESENT · AWS",
        "BUILDING THE INTERNAL CLOUD PLATFORM: CHEAPER, SAFER AND SELF-SERVE FOR EVERY TEAM.",
        [("~$26K", "SAVED PER YEAR", GREEN), ("-45%", "CI COMPUTE COST", CYAN), ("5", "SELF-SERVE DATABASES LIVE", AMBER)],
        [("BUILT THE INTERNAL PLATFORM: A DATABASE OR LAMBDA FROM ONE CONFIG FILE AND A PR", GREEN),
         ("SHARED CI/CD TEMPLATES: KEYLESS AWS ACCESS (OIDC), PILOT RELEASES, ROLLBACK", GREEN),
         ("TAG GOVERNANCE: SLACK ALERTS + ORG-WIDE POLICY THAT STOPS UNTAGGED RESOURCES", RED),
         ("CUT CI COST ~45% WITH SELF-HEALING SPOT RUNNERS, ZERO-OUTAGE CUTOVER", CYAN),
         ("AUDITED 575 RESOURCES + A RESERVED-INSTANCE PLAN: ~$26K A YEAR SAVED", CYAN),
         ("IAM AUDIT (63 PRIVILEGED USERS, 59 STALE KEYS): LEAST PRIVILEGE BY DEFAULT", RED),
         ("SHIPPED 8+ APPS TO AWS WITH HTTPS + CI/CD, INCL. A WINDOWS → LINUX MIGRATION", BLUE)],
        ["AWS", "TERRAFORM", "GITHUB ACTIONS", "ORGANIZATIONS + SCP", "EVENTBRIDGE", "FINOPS"], GREEN,
        "Forage AI, DevOps engineer, July 2026 to present: built the internal cloud platform; about $26K a year "
        "saved, 45% lower CI compute cost, 5 self-serve databases live, tag governance, IAM audit, 8+ apps shipped")
    job("job-rival.svg", "RIVAL.IO · CORTEXONE", "COMPLETED", False, "DEVOPS ENGINEER · DEC 2025 - JUN 2026 · GCP",
        "OWNED DELIVERY AND RELIABILITY FOR A US AI PLATFORM, STARTING FROM ZERO.",
        [("25+", "PROD GAPS CLOSED", AMBER), ("4+", "REPOS: CI/CD FROM ZERO", GREEN), ("5", "INSTALL TOPOLOGIES", CYAN)],
        [("BUILT CI/CD FROM ZERO ACROSS 4+ REPOS: PIPELINES, DEPLOY STANDARDS, RELEASES", GREEN),
         ("MODERNISED DEPLOYS IN 3 PHASES: VM IMAGES → CONTAINERS → GCS ARTIFACTS", BLUE),
         ("CLOSED 25+ KUBERNETES + TERRAFORM GAPS: WORKLOAD IDENTITY, AUTO-ROLLBACK", AMBER),
         ("OBSERVABILITY: MANAGED PROMETHEUS + 9 ALERTS (CRASHLOOPS, MEMORY, 5XX, QUEUES)", CYAN),
         ("SECURITY IN EVERY RELEASE: CODE, SECRETS + IAC SCANS, OPA GATEKEEPER POLICIES", RED),
         ("BUILT THE SELF-HOSTED INSTALLER (BELOW); HARDENED POSTGRESQL + VALKEY WITH TLS", GREEN)],
        ["GCP", "GKE", "KNATIVE", "TERRAFORM", "KUSTOMIZE", "PROMETHEUS", "OPA"], BLUE,
        "Rival.io CortexOne, DevOps engineer, December 2025 to June 2026: CI/CD from zero across 4+ repos, 25+ "
        "production gaps closed, GKE observability, security in every release, built the self-hosted installer")
    installer()
    card("card-airline.svg", "P3_AIRLINE.EXE", ("AIRLINE DISRUPTION", "RECOVERY"),
         ["RE-PLANS A WHOLE AIRLINE EVERY HOUR.", "REPLAYED ON THE REAL JAN 2026 STORM."],
         [("97%", "ON TIME", GREEN), ("$197M", "LESS DISRUPTION", AMBER), ("6S", "FULL RE-PLAN", CYAN)],
         ["MILP", "CP-SAT", "BEDROCK NOVA", "STEP FUNCTIONS", "TERRAFORM"], plane_icon,
         "PUBLIC · V2: CREW HOTELS", AMBER,
         "Airline disruption recovery: 97% on time, $197M less disruption cost, 6 s re-plan")
    card("card-battery.svg", "P2_BATTERY.EXE", ("BATTERY FLEET", "TRADING"),
         ["290 MW VIRTUAL POWER PLANT.", "245 DAYS OF REAL GB MARKET DATA."],
         [("+23%", "VS BASELINE", GREEN), ("67%", "OF PERFECT", AMBER), ("20S", "DECISION LOOP", CYAN)],
         ["QUANTILE FORECAST", "FLEET MILP", "RISK GATE", "MQTT TWINS", "SERVERLESS"], battery_icon,
         "PUBLIC · OPEN SOURCE", GREEN,
         "Battery fleet trading: +23% vs baseline, 67% of perfect foresight, 20 s decision loop")
    card("card-gpu.svg", "GPU_K8S.EXE", ("GPU KUBERNETES", "CLUSTER AUTOMATION"),
         ["BARE UBUNTU → GPU WORKER IN ONE RUN.", "ARGOCD APP-OF-APPS, SYNC WAVES."],
         [("~100", "GPU METRICS", CYAN), ("MIG", "A100 / H100", AMBER), ("5", "CI GATES", GREEN)],
         ["KUBEADM", "GPU OPERATOR", "DCGM", "KYVERNO", "ANSIBLE"], gpu_icon,
         "PRIVATE REPO · JUN 2026", CYAN,
         "GPU Kubernetes cluster automation: kubeadm, NVIDIA GPU Operator, DCGM metrics, Kyverno, Ansible")
    card("card-threat.svg", "THREAT_REMEDIATION.EXE", ("THREAT DETECTION", "+ AUTO-REMEDIATION"),
         ["PUBLIC S3 + GUARDDUTY FINDINGS", "FIXED BY LAMBDA, NO HUMAN IN THE LOOP."],
         [("<60S", "TO REMEDIATE", RED), ("5", "AWS SERVICES", AMBER), ("MFA", "ENFORCED", GREEN)],
         ["AWS CONFIG", "GUARDDUTY", "INSPECTOR", "EVENTBRIDGE", "TERRAFORM"], shield_icon,
         "PRIVATE REPO · JUN 2025", RED,
         "Threat detection and auto-remediation on AWS: under 60 s to remediate, GuardDuty, Config, Inspector")
    stack()
    achievements()
    button("btn-email.svg", "EMAIL", AMBER)
    button("btn-linkedin.svg", "LINKEDIN", BLUE)
    button("btn-credly.svg", "CREDLY", GREEN)
    footer()
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs")
