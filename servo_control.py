import time
from gpiozero import Servo

class ServoMotor:
    def __init__(self, pin):
        self.servo = Servo(pin)

    def set_angle(self, angle):
        if angle not in [0, 45, 90, 180]:
            raise ValueError("Angle must be 0, 45, 90, or 180")

        # The Servo library expects a value between -1 (fully clockwise) and 1 (fully counter-clockwise)
        # We need to map our angles (0-180) to this range (-1 to 1)
        if angle == 0:
            self.servo.min()
        elif angle == 45:
            self.servo.value = -0.5
        elif angle == 90:
            self.servo.mid()
        elif angle == 180:
            self.servo.max()

        time.sleep(1) # Give the servo time to move

    def cleanup(self):
        self.servo.detach()
