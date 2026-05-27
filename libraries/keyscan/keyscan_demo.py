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
@Description: Key scan demo

Copyright 2024 - 2024 quectel
'''
from machine import Pin
from usr.keyscan import Key


if __name__ == "__main__":
    k1_pin = Pin.GPIO4
    k2_pin = Pin.GPIO30

    def event_cb(k, event):
        name = "k1" if k.pin == k1_pin else "k2"
        if event == Key.Event.PRESSED:
            print("{} pressed".format(name))
        elif event == Key.Event.RELEASED:
            print("{} released after {} seconds".format(name, k.sec))
        elif event == Key.Event.LONG_PRESSED:
            print("{} long pressed for {} seconds".format(name, k.sec))

    # Key1: press/release detection, continuous mode, active low
    Key(k1_pin, Key.WorkMode.CONTINUOUS, 20, 0,
        Key.Event.PRESSED | Key.Event.RELEASED, event_cb)

    # Key2: press/release/long press at 2s, 4s, 6s
    Key(k2_pin, Key.WorkMode.CONTINUOUS, 20, 0,
        Key.Event.PRESSED | Key.Event.RELEASED, event_cb, [2, 4, 6])

    print("Key scan started, waiting for input...")
