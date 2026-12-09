import os

LINE = "My dad changes the Wi-Fi password monthly and tells no one, so the whole family just uses the neighbor's."

# Gate: one line, 1-140 characters, really about Wi-Fi passwords.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert "\n" not in LINE, "line must be a single line"
assert "Wi-Fi password" in LINE, "line must be about Wi-Fi passwords"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
