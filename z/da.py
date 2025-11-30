import random, math

# ======================================================
# GLOBAL SETTINGS
# ======================================================
WIDTH  = 1200
HEIGHT = 1200
TILE    = 300
GRID_W  = 4
GRID_H  = 4
STROKE_WIDTH = 8

# Drawing layers = pen colors (order = pen sequence)
LAYER_ORDER = [
    "black", "red", "blue", "yellow",
    "magenta", "cyan",
    "#D77A37", "#F2D479", "#5A6C57"   # midcentury colors
]

# Color palettes per style
PALETTES = {
    "bauhaus":    ["black", "red", "blue", "yellow"],
    "memphis":    ["black", "magenta", "cyan", "yellow", "blue"],
    "midcentury": ["black", "#D77A37", "#F2D479", "#5A6C57"],
    "minimal":    ["black"],
    "opart":      ["black"]
}


# ======================================================
# GEOMETRY HELPERS
# ======================================================
def move_to(points):
    """Convert list of (x,y) to SVG move/line path."""
    return f"M{points[0][0]},{points[0][1]} " + " ".join(f"L{x},{y}" for x,y in points[1:])

def hatch_fill(x, y, w, h, step=20, angle=45):
    """Hatching fill as multiple line paths."""
    lines = []
    rad = math.radians(angle)
    dx = math.cos(rad) * step
    dy = math.sin(rad) * step

    count = int((w+h)/step) + 5

    for i in range(count):
        x1 = x + dx * i
        y1 = y
        x2 = x
        y2 = y + dy * i
        lines.append(f"M{x1},{y} L{x},{y2}")

    return lines


# ======================================================
# ORGANIC SHAPES (MIDCENTURY + MEMPHIS)
# ======================================================
def organic_blob(x, y, size):
    pts = []
    cx, cy = x + size/2, y + size/2
    for i in range(60):
        t = i / 60 * math.tau
        r = (size/2) * (0.75 + random.uniform(-0.15, 0.25))
        px = cx + r * math.cos(t)
        py = cy + r * math.sin(t)
        pts.append((px, py))
    return move_to(pts) + " Z"

def boomerang_shape(x, y, size):
    pts=[]
    cx, cy = x + size/2, y + size/2
    for i in range(80):
        t=i/80*math.tau
        r=(size/2)*(0.7+0.3*math.sin(2*t))
        px=cx+r*math.cos(t)
        py=cy+r*math.sin(t)*0.6
        pts.append((px,py))
    return move_to(pts)+" Z"

def squiggle(x, y, size):
    pts=[]
    for i in range(40):
        t=i/40
        px = x + t*size
        py = y + math.sin(t*math.tau*2)*size*0.2
        pts.append((px,py))
    return move_to(pts)

def confetti(x, y):
    xx = x + random.randint(0, TILE)
    yy = y + random.randint(0, TILE)
    return f"M{xx},{yy} L{xx+8},{yy+8}"


# ======================================================
# BASIC SHAPES (BAUHAUS)
# ======================================================
def quarter_circle(x, y, r, q):
    cmds={
        0:f"M{x+r},{y+r} A{r},{r} 0 0 0 {x},{y+r}",
        1:f"M{x},{y+r} A{r},{r} 0 0 0 {x+r},{y+r}",
        2:f"M{x},{y} A{r},{r} 0 0 0 {x+r},{y}",
        3:f"M{x+r},{y} A{r},{r} 0 0 0 {x},{y}",
    }
    return cmds[q]

def half_circle(x, y, r, d):
    if d=="left":  return f"M{x+r},{y} A{r},{r} 0 0 0 {x+r},{y+2*r}"
    if d=="right": return f"M{x},{y} A{r},{r} 0 0 1 {x},{y+2*r}"
    if d=="up":    return f"M{x},{y+r} A{r},{r} 0 0 1 {x+2*r},{y+r}"
    if d=="down":  return f"M{x},{y+r} A{r},{r} 0 0 0 {x+2*r},{y+r}"

def triangle(x,y,s,m):
    if m=="tl": return f"M{x},{y} L{x+s},{y} L{x},{y+s} Z"
    if m=="tr": return f"M{x+s},{y} L{x+s},{y+s} L{x},{y} Z"
    if m=="bl": return f"M{x},{y+s} L{x+s},{y+s} L{x},{y} Z"
    if m=="br": return f"M{x+s},{y+s} L{x+s},{y} L{x},{y+s} Z"

def bar_v(x,y,w,h): return f"M{x+w/2},{y} L{x+w/2},{y+h}"
def bar_h(x,y,w,h): return f"M{x},{y+h/2} L{x+w},{y+h/2}"


# ======================================================
# STYLE-TILE GENERATORS (return: list[(color,path)])
# ======================================================

def style_bauhaus(x,y):
    res=[]
    r=TILE//2
    shape=random.choice(["quarter","half","triangle","bar_v","bar_h","slice"])

    color=random.choice(PALETTES["bauhaus"])

    if shape=="quarter":
        res.append((color, quarter_circle(x,y,r,random.randint(0,3))))
    elif shape=="half":
        res.append((color, half_circle(x,y,r,random.choice(["left","right","up","down"]))))
    elif shape=="triangle":
        res.append((color, triangle(x,y,TILE,random.choice(["tl","tr","bl","br"]))))
    elif shape=="bar_v":
        res.append((color, bar_v(x,y,TILE,TILE)))
    elif shape=="bar_h":
        res.append((color, bar_h(x,y,TILE,TILE)))
    elif shape=="slice":
        hatch = hatch_fill(x,y,TILE,TILE,step=20,angle=random.choice([30,45,60]))
        for h in hatch:
            res.append((color,h))
    return res


def style_memphis(x,y):
    res=[]
    shape=random.choice(["squiggle","wave","triangle","confetti","dots"])
    color=random.choice(PALETTES["memphis"])

    if shape=="squiggle":
        res.append((color, squiggle(x,y,TILE)))
    elif shape=="wave":
        res.append((color, squiggle(x,y,TILE)))
    elif shape=="triangle":
        res.append((color, triangle(x,y,TILE,random.choice(["tl","tr","bl","br"]))))
    elif shape=="confetti":
        for _ in range(10):
            res.append((color, confetti(x,y)))
    elif shape=="dots":
        for _ in range(25):
            xx=x+random.randint(0,TILE)
            yy=y+random.randint(0,TILE)
            res.append((color,f"M{xx},{yy} L{xx+2},{yy+2}"))
    return res


def style_midcentury(x,y):
    res=[]
    shape=random.choice(["blob","boomerang","bar_v","bar_h"])
    color=random.choice(PALETTES["midcentury"])

    if shape=="blob":
        res.append((color, organic_blob(x,y,TILE)))
    elif shape=="boomerang":
        res.append((color, boomerang_shape(x,y,TILE)))
    elif shape=="bar_v":
        res.append((color, bar_v(x,y,TILE,TILE)))
    elif shape=="bar_h":
        res.append((color, bar_h(x,y,TILE,TILE)))

    # Optional grain
    if random.random()<0.25:
        hatch = hatch_fill(x,y,TILE,TILE,step=25,angle=90)
        for h in hatch:
            res.append((color,h))
    return res


def style_minimal(x,y):
    return [("black", bar_v(x,y,TILE,TILE))]


def style_opart(x,y):
    res=[]
    r=TILE//2
    for k in range(1,6):
        rr=int(r*k/6)
        res.append(("black", quarter_circle(x,y,rr,random.randint(0,3))))
    return res


STYLE_HANDLER={
    "bauhaus":style_bauhaus,
    "memphis":style_memphis,
    "midcentury":style_midcentury,
    "minimal":style_minimal,
    "opart":style_opart
}


# ======================================================
# MAIN GENERATOR (MULTI-PEN LAYERS)
# ======================================================
def generate_art(style="bauhaus", seed=None):
    # STYLE CHECK — if "cenk" → definitely raise error
    if style not in STYLE_HANDLER:
        raise ValueError(f"Unknown style '{style}'. Valid: {list(STYLE_HANDLER.keys())}")

    # SEED SYSTEM
    if seed is None:
        seed=random.randint(1,10_000_000)
    random.seed(seed)
    print("Using seed:", seed, "| style:", style)

    layers={color:[] for color in LAYER_ORDER}
    handler=STYLE_HANDLER[style]

    for gy in range(GRID_H):
        for gx in range(GRID_W):
            x=gx*TILE
            y=gy*TILE
            for col,path in handler(x,y):
                if col not in layers:
                    layers[col]=[]
                layers[col].append(path)

    filename=f"{style}_{seed}.svg"

    with open(filename,"w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
                f'viewBox="0 0 {WIDTH} {HEIGHT}">\n')

        for col in LAYER_ORDER:
            if len(layers[col])==0:
                continue
            f.write(f'<g id="layer_{col}">\n')
            for p in layers[col]:
                f.write(f'<path d="{p}" stroke="{col}" fill="none" stroke-width="{STROKE_WIDTH}" />\n')
            f.write('</g>\n')

        f.write('</svg>')

    print("Saved:", filename)
    return seed, filename


# ======================================================
# EXECUTE
# ======================================================
if __name__=="__main__":
    generate_art(style="opart")
