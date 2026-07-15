from .Logger import Logger
from .PlayerTurn import PlayerTurn

class Player:

    name = None
    units = 0
    _playerTurn = None

    log = Logger("Player")

    def __init__(self, name = None):
        if not isinstance(name, str):
            raise Exception("Player name must be a string.")
        self.name = name

    def removeUnits(self, count):
        
        self.units -= count
        self.log.debug("%s removes %s unit(s), %s remaining." % (self.name, count, self.units))
        return count

    def setUnitCount(self, count):
        self.units = count

    def addUnits(self, count):
        self.units += count

    def hasUnits(self):
        if self.units > 0:
            return True
        else:
            return False

    def getPlayerTurn(self):
        if self._playerTurn is None:
            self._playerTurn = PlayerTurn()

        return self._playerTurn
