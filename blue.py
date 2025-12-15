# blue.py —— MangoBlock BLE 設定模組（修正版）
import time
from machine import Pin, UART

# 初始化 BLE UART：UART0 (TX=GP0, RX=GP1)
ble = UART(0, baudrate=115200, tx=Pin(0), rx=Pin(1))

# BLE UUID 設定命令（全部使用 bytes）
sv_cmd_uuid = b'AT+U0FFA0\r\n'
tx_cmd_uuid = b'AT+U1FFA1\r\n'
rx_cmd_uuid = b'AT+U2FFA2\r\n'
no_cmd_uuid = b'AT+U3FFA3\r\n'

def send(data: bytes):
    ble.write(data)

def read():
    if ble.any():
        return ble.read()
    return None

def update_uuid():
    send(sv_cmd_uuid)
    time.sleep(1)
    send(tx_cmd_uuid)
    time.sleep(1)
    send(rx_cmd_uuid)
    time.sleep(1)
    send(no_cmd_uuid)
    time.sleep(1)
    print("UUID 設定完成")

def update_ble_name(name: str):
    data = b'AT+BM' + name.encode('utf-8') + b'\r\n'
    send(data)
    time.sleep(1)
    print("BLE 名稱設定完成")
