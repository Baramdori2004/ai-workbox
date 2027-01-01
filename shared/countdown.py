#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""카운트다운 스크립트 - 5부터 1까지 1초 간격으로 숫자 출력"""

import sys
import time

def countdown():
    for i in range(5, 0, -1):
        print(i)
        time.sleep(1)
    print("새해 복 많이 받으세요!")

if __name__ == "__main__":
    countdown()