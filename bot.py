from machine import Pin, UART
import time

# ===== 馬達控制 =====
M1_A = Pin(12, Pin.OUT)
M1_B = Pin(13, Pin.OUT)
M2_A = Pin(10, Pin.OUT)
M2_B = Pin(11, Pin.OUT)

def _set_motor(a, b, v):
    if v > 0:
        a.value(1); b.value(0)
    elif v < 0:
        a.value(0); b.value(1)
    else:
        a.value(0); b.value(0)

def left(v):   _set_motor(M1_A, M1_B, v)
def right(v):  _set_motor(M2_A, M2_B, -v)

def stop():    left(0); right(0)
def forward(): left(1); right(1)
def back():    left(-1); right(-1)
def left_t():  left(-1); right(1)
def right_t(): left(1); right(-1)

# ===== BLE UART =====
ble = UART(0, 115200, tx=Pin(0), rx=Pin(1))

print("BLE 車子啟動")

stop()

while True:
    if ble.any():
        ch = ble.read(1)
        if not ch:
            continue

        cmd = ch.decode().lower()

        if cmd == 'w':
            forward()
        elif cmd == 's':
            back()
        elif cmd == 'a':
            left_t()
        elif cmd == 'd':
            right_t()
        elif cmd == 'x':
            stop()

    time.sleep(0.05)
