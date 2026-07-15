
from .Logger import Logger
from .PlayerTurnOrder import PlayerTurnOrder
from .GameBoard import GameBoard
import random


class Game():
    """
        The game.

        An instance of a game. 
            - With all its pieces
            - All its players
            - All its states

        If it helps this will likely be an endpoint
    """
    _gameBoard = None
    _playerTurnOrder = None

    log = Logger("Game")

    
    def __init__(self, seed = None):
        """
            pass
        """
        random.seed(seed)

        self._gameBoard = GameBoard()
        self._playerTurnOrder = PlayerTurnOrder()

        self._playerTurnOrder.addPlayer("red")
        self._playerTurnOrder.addPlayer("green")
        self._playerTurnOrder.addPlayer("blue")

        self._gameBoard.claimTerritoriesRandom(self._playerTurnOrder.getPlayers(), 25)


    def startGame(self):
        """
            /game/start-game
        """
        pass

    def getTerritories(self):
        """
            /game/get-territories
        """
        return self._gameBoard.getTerritories()
    
    def getTerritory(self, territoryName):
        """
            /game/get-territory/:id
        """
        return self._gameBoard.getTerritory(territoryName)
    
    def attackTerritory(self):
        """
            /game/attack/:terrA/:terrB/:units
        """
        pass

    def getReinforcements(self):
        """
            /game/get-reinforcements/:player
        """
        pass

    def reinforceTerritory(self):
        """
            /game/reinforce/:terr/:units
        """
        pass

    def getState(self):
        """
            /game/state
        """
        pass

    def drawCard(self):
        """
            /game/draw-card/:player
        """
        pass

    def getPlayerHand(self):
        """
            /game/get-player-hand/:player
        """
        pass

    def discardSet(self):
        """
            /game/discard-set/:player/:set
        """
        pass

