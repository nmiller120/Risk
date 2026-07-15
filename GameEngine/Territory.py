from .Logger import Logger

class Territory:
    name = None
    units = 0
    player = None
    adjacent = None

    log = Logger("Territory")

    def __init__(self, name = None, units = 0, player = None, adjacent = []):
        self.name = name
        self.units = units
        self.player = player
        self._adjacent = adjacent

    def getName(self):
        return self.name

    def getUnits(self):
        return self.units

    def getPlayerName(self):
        if self.player is None:
            return None
        else:
            return self.player.name

    def getAdjacentNames(self):
        return self._adjacent

    def isAdjacent(self, territory):
        if territory.name in self._adjacent:
            return True
        else:
            return False

    def getStatusMessage(self):
        
        if not self.isEmpty():
            message = "%s (%s): %s Unit(s)" % (self.name, self.player.name, self.units)
        else:
            message = "%s (Empty): 0 Units(s)" % (self.name)
        return message

    def isEmpty(self):
        if self.player is None:
            return True
        else:
            return  False

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return self.name

    def addUnits(self, count, player = None):
        if player is None and self.player is None:
            raise Exception("Player not assigned to territory: '%s'." % self.name)
        
        if self.player is None:
            self.player = player
        
        if player is None:
            player = self.player

        elif self.player.name != player.name:
            raise Exception("Player: %s claims %s's territory: '%s'." % (
                self.player.name,
                player.name,
                self.name                                                          
            ))

        self.units += count

    def removeUnits(self, count):
        if self.units <= count:
            self.emptyUnits()
        else:
            self.units -= count

    def canAttack(self):
        if self.units > 1:
            return True
        else:
            return False

    def emptyUnits(self):
        self.log.debug("Empty units %s." % self.name)
        self.player = None
        self.units = 0

    def whoOwns(self):
        return self.player

    def isOwned(self):
        return self.player is not None

    def claim(self, player):
        if self.player is None:
            self.log.debug("Territory %s claimed by player %s." % (self.name, player.name))
            self.units = 1
            self.player = player
            player.removeUnits(1)
            return player
        else:
            raise Exception("Territory already claimed by Player: %s." % self.whoOwns().name)

    def getJSON(self):
        return {
            "name": self.name,
		    "units": self.units,
		    "player": self.player.name,
            "adjacent": self.getAdjacentNames()
            }

        
        


