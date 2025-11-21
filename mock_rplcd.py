class CharLCD:
    def __init__(self, i2c_expander, address, port, cols, rows, dotsize):
        print("Mock LCD initialized")

    def home(self):
        pass

    def write_string(self, value):
        print(f"Mock LCD write: {value}")

    def crlf(self):
        pass

    def clear(self):
        print("Mock LCD cleared")
