from .Player import Player
from .Logger import Logger

class PlayerTurnOrder:

    _players = []
    _turnInt = None
    log = Logger("PlayerTurnOrder")

    def __init__(self, players = []):
        for p in players:
            self.addPlayer(p)
        self._turnInt = 0
        

    def addPlayer(self, player):
        if isinstance(player, str):
            player = Player(player)
        if not isinstance(player, Player):
            raise Exception("Player must be an instance of player.")
        self._players.append(player)

    def getPlayer(self):
        return self._players[self._turnInt]

    def getPlayers(self):
        return self._players

    def getPlayerTurn(self):
        return self.getPlayer().getPlayerTurn()

    def startPlayerTurn(self):
        self.log.debug("Start player turn: %s" % self.getPlayer().name)
        self.getPlayer().getPlayerTurn().nextPhase()

    def endPlayerTurn(self):
        self.log.debug("End player turn: %s" % self.getPlayer().name)
        self.getPlayer().getPlayerTurn().endTurn()
        self._turnInt = (self._turnInt + 1) % len(self._players)

    def nextPlayerTurn(self):
        self.endPlayerTurn()
        self.startPlayerTurn()

    def nextPlayerTurnPhase(self):
        self.getPlayer().getPlayerTurn().nextPhase()

