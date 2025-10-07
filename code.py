import board
import time
import neopixel
import touchio
import usb_hid
from adafruit_debouncer import Debouncer
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode
from digitalio import DigitalInOut, Pull

pixel = neopixel.NeoPixel(board.NEOPIXEL, 1, brightness=0.2)
pixel.fill(0x0)

switch_in = DigitalInOut(board.SWITCH)
switch_in.pull = Pull.DOWN
switch = Debouncer(switch_in)

touch = touchio.TouchIn(board.TOUCH)
touch_state = False

time.sleep(1)  # avoid race condition
keyboard = Keyboard(usb_hid.devices)
keyboard_layout = KeyboardLayoutUS(keyboard)

# Define Morse Code dictionary
morse_code = {
    ".-": "A",
    "-...": "B",
    "-.-.": "C",
    "-..": "D",
    ".": "E",
    "..-.": "F",
    "--.": "G",
    "....": "H",
    "..": "I",
    ".---": "J",
    "-.-": "K",
    ".-..": "L",
    "--": "M",
    "-.": "N",
    "---": "O",
    ".--.": "P",
    "--.-": "Q",
    ".-.": "R",
    "...": "S",
    "-": "T",
    "..-": "U",
    "...-": "V",
    ".--": "W",
    "-..-": "X",
    "-.--": "Y",
    "--..": "Z",
    ".----": "1",
    "..---": "2",
    "...--": "3",
    "....-": "4",
    ".....": "5",
    "-....": "6",
    "--...": "7",
    "---..": "8",
    "----.": "9",
    "-----": "0",
}

morse = ""
done = False
DEBOUNCE = 0.15
WAIT_FOR_LONG = 0.3

while True:
    switch.update()

    if switch.rose:
        pixel.fill((255, 0, 0))
        start = time.monotonic()

    if switch.fell:
        pixel.fill(0x0)

        if not done and len(morse) < 5:
            if time.monotonic() - start < WAIT_FOR_LONG:
                print(".", end="")
                morse += "."
            else:
                print("-", end="")
                morse += "-"

            time.sleep(DEBOUNCE)

    if touch.value and not touch_state:
        pixel.fill((0, 255, 0))
        touch_state = True

    if not touch.value and touch_state:
        pixel.fill(0x0)

        if len(morse):
            letter = morse_code.get(morse, " ")
            key = Keycode
            keyboard_layout.write(letter)
        else:
            letter = " "
            keyboard.press(Keycode.SPACE)

        keyboard.release_all()
        print(" >", letter)

        morse = ""
        done = False
        touch_state = False
        time.sleep(DEBOUNCE)
