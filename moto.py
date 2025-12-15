# main.py -- Pico 小車：鍵盤控制硬體測試
from machine import Pin
import sys
import time

# GPIO 腳位設定
M1_A = Pin(12, Pin.OUT)   # 左輪
M1_B = Pin(13, Pin.OUT)

M2_A = Pin(10, Pin.OUT)   # 右輪
M2_B = Pin(11, Pin.OUT)

LED = Pin(25, Pin.OUT)

def _set_motor(pin_a, pin_b, v):
    if v > 0:
        pin_a.value(1)
        pin_b.value(0)
    elif v < 0:
        pin_a.value(0)
        pin_b.value(1)
    else:
        pin_a.value(0)
        pin_b.value(0)

def left_motor(v):
    _set_motor(M1_A, M1_B, -v)    

def right_motor(v):
    _set_motor(M2_A, M2_B, v)   


def stop_all():
    left_motor(0)
    right_motor(0)

def forward():
    left_motor(1)
    right_motor(1)

def backward():
    left_motor(-1)
    right_motor(-1)

def turn_right():
    left_motor(-1)
    right_motor(1)

def turn_left():
    left_motor(1)
    right_motor(-1)

# ==================================================
# 主程式
# ==================================================
print("Pico 小車測試（最終校正版）")
print("w=前進, s=後退, a=左轉, d=右轉, x=停止")

stop_all()
LED.off()

while True:
    ch = sys.stdin.read(1)
    if not ch:
        continue

    ch = ch.lower()

    if ch == 'w':
        print("前進")
        forward()
    elif ch == 's':
        print("後退")
        backward()
    elif ch == 'a':
        print("左轉")
        turn_left()
    elif ch == 'd':
        print("右轉")
        turn_right()
    elif ch == 'x':
        print("停止")
        stop_all()
    else:
        print("未知指令:", ch)

    LED.toggle()
    time.sleep(0.1)
