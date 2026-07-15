
from .Logger import Logger

class PlayerTurn:

    _phase = None

    RECRUIT = 0
    ATTACK = 1
    FORTIFY = 2
    OUT_OF_TURN = 3

    log = Logger("PlayerTurn")

    def __init__(self):
        self._phase = self.RECRUIT

    def nextPhase(self):
        if self._phase == self.RECRUIT:
            self._phase = self.ATTACK
        elif self._phase == self.ATTACK:
            self._phase = self.FORTIFY
        elif self._phase == self.FORTIFY:
            self._phase = self.OUT_OF_TURN
        elif self._phase == self.OUT_OF_TURN:
            self._phase = self.RECRUIT
        else:
            self._phase = self.OUT_OF_TURN

        lookup = {
            0: "Recruit",
            1: "Attack",
            2: "Fortify",
            3: "Out of Turn"
            }
        if self._phase == self.OUT_OF_TURN:
            self.log.debug("End turn.")
        else:
            self.log.debug("Turn: %s" % lookup[self._phase])

    def setPhase(self, phase):
        self._phase = phase

    def isAttackPhase(self):
        return (self._phase == self.ATTACK)

    def isRecruitPhase(self):
        return (self._phase == self.RECRUIT)

    def isFortifyPhase(self):
        return (self._phase == self.FORTIFY)

    def endTurn(self):
        self._phase = self.OUT_OF_TURN







