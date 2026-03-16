from Models.roundhole import RoundHole
from Models.roundpeg import RoundPeg
from Models.squarepeg import SquarePeg
from Models.pegadapter import SquarePegAdapter


class AdapterController:

    def __init__(self, view):
        self.view = view

    def run(self):
        hole = RoundHole(5)
        rpeg = RoundPeg(5)
        small_sqpeg = SquarePeg(5)
        large_sqpeg = SquarePeg(10)
        small_adapter = SquarePegAdapter(small_sqpeg)
        large_adapter = SquarePegAdapter(large_sqpeg)
        result = []
        result.append(f">> Round peg fits hole: {hole.fits(rpeg)} . . .")
        result.append(f">> Small square peg fits hole: {hole.fits(small_adapter)} . . .")
        result.append(f">> Large square peg fits hole: {hole.fits(large_adapter)} . . .")

        self.view.show("\n".join(result))