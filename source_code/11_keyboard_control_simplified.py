#!/usr/bin/env python3
# Simplified keyboard-control learning example for SunFounder PiDog.
# Based on the controls described in SunFounder's official tutorial:
# https://docs.sunfounder.com/projects/pidog/en/latest/python/py_11_keyboard_control.html
#
# This is a simplified adaptation, NOT a copy of SunFounder's full
# 11_keyboard_control.py. Verify action names with the installed PiDog version.

from time import sleep
from pidog import Pidog
import readchar

my_dog = Pidog()
sleep(0.5)

HELP = """
PiDog Keyboard Control — Ctrl+C to exit

w: forward       s: backward
a: turn left     d: turn right
x: stand         c: sit
z: lie down      2: push-up
3: howl          r: wag tail
f: shake head    v: stretch
"""

ACTIONS = {
    "x": "stand",
    "c": "sit",
    "z": "lie",
    "2": "pushup",
    "3": "howling",
    "r": "wag_tail",
    "f": "shake_head",
    "v": "stretch",
}


def main():
    print(HELP)
    while True:
        key = readchar.readkey().lower()

        if key == readchar.key.CTRL_C:
            break
        elif key in ("w", "s", "a", "d"):
            movement = {
                "w": "forward",
                "s": "backward",
                "a": "turn_left",
                "d": "turn_right",
            }[key]
            my_dog.do_action(movement, step_count=1, speed=70)
            my_dog.wait_all_done()
        elif key in ACTIONS:
            my_dog.do_action(ACTIONS[key], speed=70)
            my_dog.wait_all_done()
        else:
            print("Key not mapped. See the control list above.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"\033[31mERROR: {e}\033[m")
    finally:
        my_dog.close()
