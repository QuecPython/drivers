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
@Description: Battery management demo

Copyright 2024 - 2024 quectel
'''
from machine import I2C
import utime
from usr.battery import Battery


if __name__ == "__main__":
    # Initialize battery (use Power.getVbatt, no ADC args)
    # If using ADC: adc_args = (ADC.ADC0, 10, 0.0)
    battery = Battery()

    # Set environment temperature
    battery.set_temp(25)

    # Charge status callback
    def charge_callback(status):
        status_map = {0: "Not charging", 1: "Charging", 2: "Charge complete"}
        print("Charge status: {}".format(status_map.get(status, "Unknown")))

    # Read battery info 5 times
    for i in range(5):
        print("=== Reading {} ===".format(i + 1))
        print("Voltage: {}mV".format(battery.voltage))
        print("Energy: {}%".format(battery.energy))
        print("Charge status: {}".format(battery.charge_status))
        utime.sleep(2)
