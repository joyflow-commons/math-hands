from pathlib import Path
from PIL import Image, ImageGrab
import os, subprocess, sys, time

def mouse(*args):
    subprocess.run(["xdotool", *map(str, args)], check=True)

def look():
    pic = ImageGrab.grab(xdisplay=os.environ["DISPLAY"])
    pic.save("next.png")
    os.replace("next.png", "view.png")
    print("view.png", pic.size)

if sys.argv[1:] == ["blank"]:
    with Path("practice.png").open("xb") as f:
        Image.new("RGB", (640, 480), "white").save(f, "PNG")
elif sys.argv[1:] == ["look"]:
    look()
elif sys.argv[1:2] == ["stroke"] and len(sys.argv) == 4:
    x, y = map(int, sys.argv[2:])
    # A shallow U, 100 pixels wide and 30 pixels deep.
    mouse("mousemove", x - 50, y)
    time.sleep(.2)
    try:
        mouse("mousedown", 1)
        time.sleep(.1)
        for i in range(1, 41):
            t = i / 40
            mouse("mousemove", x - 50 + round(100*t),
                  y + round(120*t*(1-t)))
            time.sleep(.025)
    finally:
        mouse("mouseup", 1)
    time.sleep(.5)
    look()
else:
    sys.exit("Use: python3 studio.py blank | look | stroke X Y")
