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
@Description: TM1650 7-segment display demo

Copyright 2024 - 2024 quectel
'''
from machine import Pin
import utime
from usr.tm1650 import Tm1650


if __name__ == "__main__":
    # Initialize TM1650 with GPIO bit-banging (DIO=GPIO13, CLK=GPIO12)
    tube = Tm1650(Pin.GPIO13, Pin.GPIO12)
    print("TM1650 init success")

    # Turn on display
    tube.on()

    # Show all segments
    tube.all_show()
    utime.sleep(1)

    # Clear all
    tube.all_clear()
    utime.sleep(1)

    # Show number
    tube.show_num(1234)
    utime.sleep(1)

    # Show negative number
    tube.show_num(-537)
    utime.sleep(1)

    # Show string
    tube.show_str("HEL0")
    utime.sleep(1)

    # Show decimal point at position 2
    tube.show_dp(2)
    utime.sleep(1)

    # Turn off display
    tube.off()
    print("Demo complete")
