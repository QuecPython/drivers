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
@Description: CH423S I/O expander demo

Copyright 2024 - 2024 quectel
'''
from machine import Pin
import utime
from usr.ch423s import Ch423s


if __name__ == "__main__":
    # Initialize CH423S with GPIO bit-banging I2C (SCL=GPIO12, SDA=GPIO13)
    expander = Ch423s(Pin.GPIO12, Pin.GPIO13)
    print("CH423S init success")

    # Configure GPIO0-7 as output mode
    expander.config(dir=1)
    print("GPIO set to output mode")

    # Blink pin 5 five times
    for i in range(5):
        expander.gpio_pin(pin=5, value=1)
        print("Pin 5: High, GPIO state: {}".format(bin(expander.read_gpio())))
        utime.sleep_ms(500)
        expander.gpio_pin(pin=5, value=0)
        print("Pin 5: Low, GPIO state: {}".format(bin(expander.read_gpio())))
        utime.sleep_ms(500)

    # Set all GPIO high then low
    expander.gpio(0xFF)
    print("All high: {}".format(bin(expander.read_gpio())))
    utime.sleep_ms(500)
    expander.gpio(0x00)
    print("All low: {}".format(bin(expander.read_gpio())))

    # Open-drain output demo
    expander.reset()
    expander.config(odr=1)
    expander.gpo_h(0x0F)
    expander.gpo_l(0xF0)
    print("Open-drain mode: high=0x0F, low=0xF0")
