
from pidog import Pidog
from time import sleep

# Initialize the PiDog
my_dog = Pidog()

try:
    print("PiDog movement demonstration started")

    # Stand up
    my_dog.do_action("stand", speed=50)
    my_dog.wait_all_done()
    sleep(1)

    # Walk forward
    my_dog.do_action("forward", step_count=2, speed=50)
    my_dog.wait_all_done()
    sleep(1)

    # Turn left
    my_dog.do_action("turn_left", step_count=1, speed=50)
    my_dog.wait_all_done()
    sleep(1)

    # Turn right
    my_dog.do_action("turn_right", step_count=1, speed=50)
    my_dog.wait_all_done()
    sleep(1)

    # Return to standing
    my_dog.do_action("stand", speed=50)
    my_dog.wait_all_done()

    print("Demonstration completed")

except KeyboardInterrupt:
    print("Movement stopped")

finally:
    my_dog.close()
