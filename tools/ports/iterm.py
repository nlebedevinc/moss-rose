"""iTerm2: one .itermcolors preset per variant."""
import plistlib


def color(hex_: str, a: float = 1.0) -> dict:
    r, g, b = (int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return {
        "Alpha Component": a,
        "Blue Component": round(b, 6),
        "Color Space": "sRGB",
        "Green Component": round(g, 6),
        "Red Component": round(r, 6),
    }


def preset(t) -> str:
    p = t.colors
    keys = {f"Ansi {i} Color": color(c) for i, c in enumerate(t.ansi)}
    keys |= {
        "Background Color": color(p["base"]),
        "Foreground Color": color(p["text"]),
        "Bold Color": color(p["text"]),
        "Cursor Color": color(p["pine"]),
        "Cursor Text Color": color(p["base"]),
        "Cursor Guide Color": color(p["pine"], 0.25),
        "Selection Color": color(p["select"]),
        "Selected Text Color": color(p["text"]),
        "Link Color": color(p["sky"]),
        "Match Background Color": color(t.tints["search"]),
        "Badge Color": color(p["pine"], 0.5),
        "Tab Color": color(p["surface"]),
        "Underline Color": color(p["pine"]),
    }
    body = plistlib.dumps(keys, sort_keys=True).decode()
    header = (
        f"<!-- {t.name}: Muted rose and moss hues on quiet canvases. -->\n"
        "<!-- Generated from palette.toml by tools/build.py. -->\n"
    )
    # The comment goes after the XML declaration, which must come first.
    decl, rest = body.split("\n", 1)
    return f"{decl}\n{header}{rest}"


def build(themes) -> dict:
    return {f"{t.name}.itermcolors": preset(t) for t in themes}
