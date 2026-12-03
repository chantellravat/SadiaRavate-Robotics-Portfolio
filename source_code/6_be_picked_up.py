#!/usr/bin/env python3
# Official SunFounder PiDog example: 6. Be Picked Up
# Source: https://docs.sunfounder.com/projects/pidog/en/latest/python/py_6_be_picked_up.html

from pidog import Pidog
from time import sleep

my_dog = Pidog()
sleep(0.1)


def fly():
    my_dog.rgb_strip.set_mode('boom', color='red', bps=3)
    my_dog.legs.servo_move(
        [45, -45, 90, -80, 90, 90, -90, -90],
        speed=60
    )
    my_dog.do_action('wag_tail', step_count=10, speed=100)
    my_dog.speak('woohoo', volume=80)
    my_dog.wait_legs_done()
    sleep(1)


def stand():
    my_dog.rgb_strip.set_mode('breath', color='green', bps=1)
    my_dog.do_action('stand', speed=60)
    my_dog.wait_legs_done()
    sleep(1)


def be_picked_up():
    is_up = False
    up_flag = False
    down_flag = False

    stand()

    while True:
        ax = my_dog.accData[0]
        print(f"ax: {ax}, is up: {is_up}")

        # Gravity reference used by SunFounder's example.
        if ax < -18000:
            my_dog.body_stop()
            if not up_flag:
                up_flag = True
            if down_flag:
                is_up = False
                down_flag = False
                stand()

        if ax > -13000:
            my_dog.body_stop()
            if up_flag:
                is_up = True
                up_flag = False
                fly()
            if not down_flag:
                down_flag = True

        sleep(0.02)


if __name__ == "__main__":
    try:
        be_picked_up()
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"\033[31mERROR: {e}\033[m")
    finally:
        my_dog.close()
