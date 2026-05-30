from platform import release

from raccoon import *  # Import the raccon lib
from raccoon import button
from raccoon.step.motion import drive
from src.hardware.defs import Defs  # this line imports a definition from the l
from src.steps.arm_steps import grab_object, release_object


class M004Explanation(Mission):  # similar to public class Jkarel in Java
    """
    This is a triple quoted string, its a multline line string and is bascally a comment.
    Use this to describe the ethod and how it works

    *Desription*
    (Drive to object pickup, collect it, and drop it)
    """

    def sequence(self) -> Sequential:
        """
        this is where the code actually goes
        if you really care how it works heres the breakdown:
            def sequence(self) basically defines a function called sequence that takes the arg of itself
            the -> says the method should return a type Sequential,
            similar to public INT or public STRING in java

            return seq is actually returning the python version of ArrayList,
            with each element in the list being a method, pretty cool ngl
        """
        return seq(
            [
                # creates a heading reference that future turn_reffernce functions use
                # should ALWAYS do this because it can save time when turning and if needed
                mark_heading_reference(),
                # super cool thing here, basically mini threading implementation,
                # best used with move and arm movement
                parallel(
                    drive_forward(
                        cm=19.0239
                    ),  # small difference in the arg, you need to create the var and set it within the arg
                    seq(
                        [
                            # this section basically waits for a time or distance to pass
                            # before changing arm position
                            wait_for_seconds(3),
                            Defs.arm_servo.hold(),  # sets arm to a middle hold pos
                            # you refer to a motor, servor or sensor, using Defs.<name>, then apply method
                        ]
                    ),
                ),
                turn_left(degrees=45),
                drive_forward(cm=5),
                turn_left(degrees=45),
                # by not putting any arg for drive forward,
                # you can add .until to implement a condition
                drive_forward().until(
                    wait_for_digital(Defs.button)
                    # you'll notice that in c++ we do Extension.method,
                    # in python its often method(extension)
                ),
                drive_backward(cm=3),
                # navigation is done!
                # moving on to collection
                grab_object(),
                wall_align_backward(
                    accel_threshold=0.3
                ),  # explains itself, the arg defines the minimun speed to count as bump
                mark_heading_reference(),  # resets any errors with heading when turning
                turn_right(degrees=90),
                follow_line_single(  # drive until line function!
                    Defs.front_right_ir_sensor,  # it basically follows either the right or left side of a line
                    speed=1,
                    side=LineSide.LEFT,
                    kp=0.5,  # magic numbers that define autocorrection sensitivity
                    kd=0.1,
                ).until(
                    on_black(Defs.front_left_ir_sensor)
                    & on_black(Defs.front_right_ir_sensor)
                ),
                parallel(
                    drive_forward(cm=10),  # sets arm to dropoff  while moving forward
                    Defs.arm_servo.down(),
                ),
                # Really cool method here: basically you turn into the direction
                # that you marked previously with mark_heading reference()
                # The right or left  just means how many degrees either right or left of the
                # marked heading to turn
                # Using 0 here makes the right or left irrelevant
                turn_to_heading_right(0),
                release_object(),
                Defs.arm_servo.up(),
            ]
        )
