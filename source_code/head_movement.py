
from pidog import Pidog
from time import sleep

my_dog = Pidog()

try:
    print("Starting head movement demonstration")

    # Center the head
    my_dog.head_move([[0, 0, 0]], speed=50)
    my_dog.wait_all_done()
    sleep(1)

    # Look left
    my_dog.head_move([[0, 30, 0]], speed=50)
    my_dog.wait_all_done()
    sleep(1)

    # Look right
    my_dog.head_move([[0, -30, 0]], speed=50)
    my_dog.wait_all_done()
    sleep(1)

    # Return to center
    my_dog.head_move([[0, 0, 0]], speed=50)
    my_dog.wait_all_done()

    print("Head movement demonstration completed")

finally:
    my_dog.close()
