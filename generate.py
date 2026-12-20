from tokens.check import pin, render, root

css = render()
(root / "ruve.css").write_bytes(css)
(root / "release.lock").write_bytes(pin(css))
