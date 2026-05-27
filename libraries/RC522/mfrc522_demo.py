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
@Description: RC522 RFID module demo

Copyright 2024 - 2024 quectel
'''
from machine import Pin
import utime
from usr.mfrc522 import Mfrc522_spi


if __name__ == "__main__":
    # Initialize RC522 via SPI, RST on GPIO12, IRQ on GPIO11
    reader = Mfrc522_spi(pin_rst=Pin.GPIO12, pin_irq=Pin.GPIO11)
    print("RC522 init success")

    # Read card ID
    card_id = reader.read_id()
    print("Card ID: {}".format(card_id))

    # Read data from block 0x01
    data = reader.Mfrc522_Read(0x01)
    if data:
        print("Block 0x01 data: {}".format(data))

    # Write data to block 0x01
    write_data = [0x00, 0x0A, 0x10, 0x00, 0x0C, 0x00, 0xA0, 0x05,
                  0x00, 0x40, 0x40, 0x00, 0x10, 0x20, 0x00, 0x00]
    reader.Mfrc522_Write(0x01, write_data)
    print("Data written to block 0x01")

    # Read back and verify
    read_back = reader.Mfrc522_Read(0x01)
    if read_back:
        print("Verify read: {}".format(read_back))
