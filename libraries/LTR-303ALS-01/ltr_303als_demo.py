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
@Description: LTR-303ALS-01 ambient light sensor demo

Copyright 2024 - 2024 quectel
'''
from machine import ExtInt
import utime
from usr.ltr_303als import ltr_303als


if __name__ == "__main__":
    # Light interrupt threshold callback
    def light_callback(light):
        ch1, ch0 = light
        print("Light interrupt triggered! CH1: {}, CH0: {}".format(ch1, ch0))

    # Initialize LTR-303ALS-01 with interrupt on GPIO32, threshold 100, falling edge
    als = ltr_303als(ExtInt.GPIO32, 100, light_callback,
                     intr_output_mode=ltr_303als.IRQ_FALLING)
    print("LTR-303ALS-01 init success")

    # Read ambient light data 10 times
    for i in range(10):
        data = als.read()
        if data:
            print("Reading {}: CH1: {}, CH0: {}".format(i + 1, data[0], data[1]))
        else:
            print("Reading {}: data not ready".format(i + 1))
        utime.sleep(1)
