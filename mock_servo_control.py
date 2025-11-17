class ServoMotor:
    def __init__(self, pin):
        print(f"Initializing mock servo on pin {pin}")

    def set_angle(self, angle):
        print(f"Setting mock servo angle to {angle}")

    def cleanup(self):
        print("Cleaning up mock servo")
