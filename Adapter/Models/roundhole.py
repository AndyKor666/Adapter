class RoundHole:

    def __init__(self, radius):
        self.radius = radius

    def getRadius(self):
        return self.radius

    def fits(self, peg):
        return peg.getRadius() <= self.radius