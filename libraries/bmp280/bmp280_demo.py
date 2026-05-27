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
@Description: BMP280 barometric pressure sensor demo

Copyright 2024 - 2024 quectel
'''
from machine import I2C
import utime
from usr.bmp280 import BMP280


if __name__ == "__main__":
    i2c_dev = I2C(I2C.I2C0, I2C.STANDARD_MODE)

    # Initialize BMP280, default address 0x76
    sensor = BMP280(i2c_dev, 0x76)
    sensor.init()

    # Read temperature and pressure 5 times
    for i in range(5):
        temp, press = sensor.read_data()
        print("=== Reading {} ===".format(i + 1))
        print("Temperature: {:.2f} C".format(temp))
        print("Pressure: {:.2f} hPa".format(press))
        utime.sleep(2)
