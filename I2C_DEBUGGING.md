# I2C Debugging Guide

The `OSError: [Errno 5] Input/output error` indicates that your Raspberry Pi cannot communicate with the LCD screen. This is a common hardware issue. Here’s a step-by-step guide to help you troubleshoot the connection.

### 1. Enable I2C on Your Raspberry Pi

First, ensure that the I2C interface is enabled on your Raspberry Pi.

-   Open a terminal on your Raspberry Pi.
-   Run the command: `sudo raspi-config`
-   Navigate to `Interface Options` -> `I2C`.
-   Select `<Yes>` to enable the I2C interface.
-   Reboot your Raspberry Pi for the changes to take effect.

### 2. Check for Connected I2C Devices

After enabling I2C, you can check which devices are detected on the I2C bus.

-   Open a terminal and run the following command:
    ```bash
    i2cdetect -y 1
    ```
-   This command will scan the I2C bus and display a grid of addresses. If your LCD is connected correctly, you should see its address listed (usually `0x27` or `0x3F`).

    **Example Output (with a device at 0x27):**
    ```
         0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
    00:          -- -- -- -- -- -- -- -- -- -- -- -- --
    10: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    20: -- -- -- -- -- -- -- 27 -- -- -- -- -- -- -- --
    30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    50: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    60: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- --
    70: -- -- -- -- -- -- -- --
    ```

-   **If no address is shown:** This means the Raspberry Pi cannot detect your LCD. Double-check your wiring.
-   **If a different address is shown:** You need to update the `address` in the `1.3.py` script to match the detected address.

### 3. Verify Your Wiring

Incorrect wiring is the most common cause of this error. Please check the following connections between your Raspberry Pi and the I2C module on your LCD:

-   **GND** on the LCD module -> **GND** on the Raspberry Pi.
-   **VCC** on the LCD module -> **5V** on the Raspberry Pi.
-   **SDA** on the LCD module -> **SDA** (GPIO 2) on the Raspberry Pi.
-   **SCL** on the LCD module -> **SCL** (GPIO 3) on the Raspberry Pi.

Ensure the connections are secure and the pins are correctly identified.

### 4. Adjust the LCD Contrast

Sometimes, the LCD is working but the contrast is too low, making it appear blank. Look for a small potentiometer on the back of the I2C module and use a screwdriver to adjust it until you can see the text.

By following these steps, you should be able to resolve the I2C communication issue with your LCD.
