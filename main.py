import os

LINE = '"The client changed the $42K quote at 4:42," I told Mara. They hadn\'t; I\'d attached last quarter\'s PDF. She defended me on the 5 PM call, then quietly forwarded their unchanged email.'

assert 1 <= len(LINE) <= 280
assert "\n" not in LINE
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
