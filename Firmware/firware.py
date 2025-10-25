import time
import board
import digitalio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode

# ---- PINS ----
ROWS = [board.GP0, board.GP1, board.GP2, board.GP3, board.GP4, board.GP5]
COLS = [board.GP6, board.GP7, board.GP8, board.GP9, board.GP10, board.GP11,
        board.GP12, board.GP13, board.GP14, board.GP15, board.GP16, board.GP17,
        board.GP18, board.GP19]

# ---- INIT ROWS & COLS ----
rows = [digitalio.DigitalInOut(pin) for pin in ROWS]
for r in rows
    r.direction = digitalio.Direction.OUTPUT
    r.value = True  # inactive

cols = [digitalio.DigitalInOut(pin) for pin in COLS]
for c in cols
    c.direction = digitalio.Direction.INPUT
    c.pull = digitalio.Pull.UP

# ---- USB HID ----
kbd = Keyboard(usb_hid.devices)

# ---- KEYMAP ----
keymap = [
    # Row 0
    [Keycode.ESCAPE, Keycode.F1, Keycode.F2, Keycode.F3, Keycode.F4,
     Keycode.F5, Keycode.F6, Keycode.F7, Keycode.F8, Keycode.F9,
     Keycode.F10, Keycode.F11, Keycode.F12, Keycode.DELETE],

    # Row 1
    [Keycode.GRAVE_ACCENT, Keycode.ONE, Keycode.TWO, Keycode.THREE, Keycode.FOUR,
     Keycode.FIVE, Keycode.SIX, Keycode.SEVEN, Keycode.EIGHT, Keycode.NINE,
     Keycode.ZERO, Keycode.MINUS, Keycode.EQUALS, Keycode.BACKSPACE],

    # Row 2
    [Keycode.TAB, Keycode.Q, Keycode.W, Keycode.E, Keycode.R, Keycode.T,
     Keycode.Y, Keycode.U, Keycode.I, Keycode.O, Keycode.P,
     Keycode.LEFT_BRACKET, Keycode.RIGHT_BRACKET, Keycode.BACKSLASH],

    # Row 3
    [Keycode.CAPS_LOCK, Keycode.A, Keycode.S, Keycode.D, Keycode.F, Keycode.G,
     Keycode.H, Keycode.J, Keycode.K, Keycode.L, Keycode.SEMICOLON,
     Keycode.QUOTE, Keycode.ENTER, None],

    # Row 4
    [Keycode.LEFT_SHIFT, Keycode.Z, Keycode.X, Keycode.C, Keycode.V, Keycode.B,
     Keycode.N, Keycode.M, Keycode.COMMA, Keycode.PERIOD, Keycode.SLASH,
     Keycode.RIGHT_SHIFT, None, None],

    # Row 5 (arrow cluster up)
    [None, Keycode.UP_ARROW, None, None, None, None, None, None, None, None, None, None, None, None],

    # Row 6 (bottom modifiers)
    [Keycode.LEFT_CONTROL, Keycode.LEFT_GUI, Keycode.LEFT_ALT, Keycode.SPACE,
     Keycode.RIGHT_ALT, None, Keycode.RIGHT_ALT, Keycode.FN, Keycode.RIGHT_CONTROL, None, None, None, None, None],

    # Row 7 (arrow cluster leftdownright)
    [None, Keycode.LEFT_ARROW, Keycode.DOWN_ARROW, Keycode.RIGHT_ARROW, None, None, None, None, None, None, None, None, None, None]
]

# ---- DEBOUNCE ----
prev_state = [[False for _ in COLS] for _ in ROWS]

# ---- MAIN LOOP ----
while True
    for r_i, r in enumerate(rows)
        r.value = False  # activate row
        for c_i, c in enumerate(cols)
            pressed = not c.value  # active low
            key = keymap[r_i][c_i]

            if key is None
                continue  # skip empty keys

            if pressed and not prev_state[r_i][c_i]
                kbd.press(key)
            elif not pressed and prev_state[r_i][c_i]
                kbd.release(key)

            prev_state[r_i][c_i] = pressed
        r.value = True
    time.sleep(0.01)  # small delay for debouncing
