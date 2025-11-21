BCM = 1
OUT = 1
IN = 1
PUD_UP = 1
HIGH = 1
LOW = 0

def setmode(mode):
    print(f"Mock GPIO mode set to {mode}")

def setup(pin, mode, pull_up_down=None):
    print(f"Mock GPIO pin {pin} setup as {mode}")

def output(pin, value):
    print(f"Mock GPIO pin {pin} set to {value}")

def input(pin):
    return 1

def cleanup():
    print("Mock GPIO cleanup")
