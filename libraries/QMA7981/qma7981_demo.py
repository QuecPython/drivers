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
@Description: QMA7981 accelerometer demo

Copyright 2024 - 2024 quectel
'''
from machine import ExtInt
import utime
from usr.qma7981 import qma7981


if __name__ == "__main__":
    # Interrupt callback
    def motion_callback(event, data):
        event_map = {
            qma7981.SIG_MOT_INT: "Significant motion",
            qma7981.ANY_MOT_INT_X: "Any motion X",
            qma7981.ANY_MOT_INT_Y: "Any motion Y",
            qma7981.ANY_MOT_INT_Z: "Any motion Z",
            qma7981.NO_MOT_INT: "No motion",
            qma7981.HAND_RAISE_INT: "Hand raise",
            qma7981.HAND_DOWN_INT: "Hand down",
            qma7981.STEP_INT: "Step",
        }
        print("Event: {}, Data: {}".format(event_map.get(event, "Unknown"), data))

    # Initialize QMA7981 with INT1 on GPIO33, falling edge trigger
    sensor = qma7981(motion_callback, INT1=ExtInt.GPIO33,
                     INT1_output_mode=qma7981.IRQ_FALLING)
    print("QMA7981 init success")

    # Enable any motion interrupt with threshold 200
    sensor.set_any_motion_intr(True, threshod=200, sample_times=1)

    # Read acceleration data 10 times
    for i in range(10):
        acc = sensor.readacc()
        print("Reading {}: X={:.2f} Y={:.2f} Z={:.2f} mg".format(
            i + 1, acc[0], acc[1], acc[2]))
        utime.sleep(1)

    # Read step count
    steps = sensor.readstep()
    print("Step count: {}".format(steps))
