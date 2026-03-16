import math
from Models.roundpeg import RoundPeg

class SquarePegAdapter(RoundPeg):

    def __init__(self, peg):
        self.peg = peg

    def getRadius(self):
        return (self.peg.getWidth() * math.sqrt(2)) / 2