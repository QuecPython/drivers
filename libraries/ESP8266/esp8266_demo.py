# Copyright (c) Quectel Wireless Solution, Co., Ltd.All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

'''
@Author: QuecPython
@Date: 2024
@Description: ESP8266 WiFi module demo

Copyright 2024 - 2024 quectel
'''
from machine import UART
import utime
from usr.esp8266 import Esp8266_ap


if __name__ == "__main__":
    # Initialize ESP8266 via UART2 with SLIP protocol
    esp = Esp8266_ap(UART.UART2)
    print("ESP8266 init success")

    # Configure WiFi AP: set SSID and password
    ret = esp.set_ap(name='MyWiFiAP', pwd='12345678')
    if ret == 0:
        print("AP configured successfully")
    else:
        print("AP configuration failed")

    # Enable WiFi and setup routing
    ret = esp.wifi_on()
    if ret == 0:
        print("WiFi network is up")
    else:
        print("WiFi network startup failed")

    # Keep running
    try:
        while True:
            utime.sleep(10)
    except KeyboardInterrupt:
        esp.wifi_off()
        print("WiFi module stopped")
