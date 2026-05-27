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
@Description: PL51NF001 NFC temperature tag demo

Copyright 2024 - 2024 quectel
'''
from usr.PL51NF001 import PL5NF001


if __name__ == "__main__":
    # Initialize PL51NF001 with GPIO bit-banging (CLK=GPIO9, DIO=GPIO8)
    nfc = PL5NF001()
    print("PL51NF001 init success")

    # Send command and read temperature data
    nfc.start_signal()
    nfc.write_data(0x00)
    nfc.wait_ack()
    nfc.write_data(0x01)
    nfc.wait_ack()

    # Read 81 data bytes with ACK, then final byte with NACK
    for i in range(81):
        data = nfc.read_byte(1)
        print("Byte {}: {}".format(i, data))

    last = nfc.read_byte(0)
    print("Final byte: {}".format(last))

    nfc.stop_signal()
    print("Read complete")
