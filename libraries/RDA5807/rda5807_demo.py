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
@Description: RDA5807 FM radio demo

Copyright 2024 - 2024 quectel
'''
from machine import Pin
import utime
from usr.rda5807 import RDA5807


if __name__ == "__main__":
    # Initialize RDA5807 with GPIO bit-banging I2C (CLK=GPIO2, DIO=GPIO3)
    radio = RDA5807(rdaclk=Pin.GPIO2, rdadio=Pin.GPIO3)
    print("RDA5807 init success")

    # Set volume to 10 (0-15)
    radio.vol_set(10)
    print("Volume set to 10")

    # Set frequency to 101.1 MHz (unit: 10KHz)
    radio.freq_set(10110)
    print("Frequency set to 101.1 MHz")
    utime.sleep(2)

    # Get signal strength
    rssi = radio.rssi_get()
    print("Signal strength (RSSI): {}".format(rssi))

    # Auto seek next channel
    freq = radio.seek_channel()
    print("Found channel: {} (10KHz)".format(freq))

    # Enable bass boost
    radio.bass_set(1)
    print("Bass boost enabled")

    # Mute
    radio.mute_set(1)
    print("Muted")
    utime.sleep(1)

    # Unmute
    radio.mute_set(0)
    print("Unmuted")

    # Disable FM
    radio.fm_enable(0)
    print("FM radio disabled")
