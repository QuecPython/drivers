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
@Description: AW9523B GPIO expansion chip demo

Copyright 2024 - 2024 quectel
'''
from machine import I2C
import utime
from usr.aw9523 import AW9523


if __name__ == "__main__":
    i2c_dev = I2C(I2C.I2C1, I2C.STANDARD_MODE)

    # Interrupt callback
    def int_callback(pin_data):
        pin, level = pin_data
        print("Pin {} level changed! Current: {}".format(pin, "High" if level else "Low"))

    # Initialize AW9523B, address 0x58, interrupt pin 1
    expander = AW9523(i2c_dev, int_pin=1, int_callback=int_callback)

    # Configure pin 0-3 as output, set low
    for i in range(4):
        expander.pin(i, mode=0, value=0)

    # Configure pin 8-11 as input, enable interrupt
    for i in range(8, 12):
        expander.pin(i, mode=1, interrupt_enable=1)

    # LED blink on pin 0
    for _ in range(5):
        expander.pin(0, value=1)
        print("Pin 0: High")
        utime.sleep_ms(500)
        expander.pin(0, value=0)
        print("Pin 0: Low")
        utime.sleep_ms(500)

    # Read input pins
    for i in range(8, 12):
        level = expander.read(i)
        print("Pin {} level: {}".format(i, "High" if level else "Low"))

    # Read all pin states
    print("All pins: {}".format(bin(expander.gpio)))
