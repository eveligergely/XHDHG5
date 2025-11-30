import random
import math

class EGPakli:
    def __init__(self):
        self.szin = ["red", "blue", "green", "yellow", "purple", "orange", "cyan", "pink"]

    def parok(self):
        p = self.szin + self.szin
        random.shuffle(p)
        return p

def EGido(i):
    return math.floor(i)
