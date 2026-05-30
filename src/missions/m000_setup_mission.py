from raccoon import *
from src.hardware.defs import Defs


class M000SetupMission(SetupMission):
    """
    Runs once before the match.

    The setup mission is the right place for:
      - Moving servos to their starting positions
      - Running a basic drivetrain smoke test
      - Waiting for the light-start signal or a button press
    """

    def sequence(self) -> Sequential:
        return seq(
            [
                # Move arm and claw to known starting positions
                Defs.arm_servo.up(),
                Defs.claw_servo.open(),
                # Temporary smoke test: verify the drivetrain can move without
                # requiring external IR sensors or calibration surfaces.
                drive_forward(cm=20),
                drive_backward(cm=20),
                # Wait for the human to press the button -> Handled automatically
                # - wait for light if light sensor is available
                # - wait for button if dev mode or no WFL sensor found
            ]
        )
