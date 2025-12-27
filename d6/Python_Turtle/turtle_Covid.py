import time
from turtle import *

speed(10.2)
color('cyan')
title('COVID')
bgcolor('black')
b = 200
while b > 0:
    left(b)
    forward(b * 3)
    b -= 1
time.sleep(5)
