
from pidog import Pidog
from time import sleep

my_dog = Pidog()

try:
    print("Starting LED demonstration")

    # Blue breathing light
    my_dog.rgb_strip.set_mode(
        "breath",
        color="blue",
        bps=1
    )
    sleep(3)

    # Change to a steady green light
    my_dog.rgb_strip.set_mode(
        "steady",
        color="green"
    )
    sleep(3)

    # Turn off the LED strip
    my_dog.rgb_strip.close()

    print("LED demonstration completed")

finally:
    my_dog.close()
