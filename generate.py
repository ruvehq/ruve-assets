from tokens.check import pin, render, root

css = render()
(root / "ruve.css").write_bytes(css)
(root / "release.lock").write_bytes(pin(css))

# Outlined lettering keeps the horizontal lockup independent of installed fonts.
from tokens.check import colors
exports = root.parent / "exports"
letters = (root.parent / "wordmark.paths").read_text()
mark = (root / "mark.svg").read_text().split(">", 1)[1].split("</svg>")[0].strip()
for mode in ("light", "dark"):
    ink = colors["charcoal" if mode == "light" else "cream"]
    path = mark if mode == "light" else mark.replace(colors["terracotta"], colors["orange"])
    for shape, view, text in (("square", "32 9 1080 1080", ""),
                              ("horizontal", "-8 -8 238 84", letters)):
        transform = "translate(-8 -12) scale(.084)" if text else "translate(0)"
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" fill="{ink}">\n'
               f'  <title>Ruve</title>\n  <g transform="{transform}">{path}</g>\n{text}</svg>\n')
        (exports / f"ruve-{shape}-{mode}.svg").write_bytes(svg.encode())
