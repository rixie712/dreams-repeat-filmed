import os

# The repeat song: Fleetwood Mac's Dreams, whose soft drum pulse
# makes even bad weather feel like a film set.
LINE = "“Dreams” — Fleetwood Mac: the soft drum pulse makes even bad weather feel professionally filmed."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 200, len(LINE)
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("filmed."), "the cinema punchline lands last"
assert "Fleetwood Mac" in LINE and "drum pulse" in LINE
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
