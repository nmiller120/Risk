from Player import Player
from PlayerTurn import PlayerTurn
from GameBoard import GameBoard
from Logger import Logger
from PlayerTurnOrder import PlayerTurnOrder

class GameState:

    _inGame = False
    _exit = False
    _gameBoard = None
    _playerTurnOrder = None
    log = Logger("GameState")

    def __init__(self):
        self.reset()

    def isExited(self):
        return self._exit
    
    def exitGame(self):
        self._exit = True

    def inGame(self):
        return self._inGame

    def endGame(self):
        self.log.debug("Ending game.")
        self._inGame = False

    def addPlayer(self, player):
        self._playerTurnOrder.addPlayer(player)

    def whosTurn(self):
        return self._playerTurnOrder.gePlayer()

    def getPlayers(self):
        return self._playerTurnOrder.getPlayers()

    def getNumberOfPlayers(self):
        return len(self.getPlayers())
    

    def startGame(self):
        self.log.debug("Starting game!")
        self._inGame = True

    def reset(self):
        self._playerTurnOrder = PlayerTurnOrder()
        self._gameBoard = GameBoard()
        self._inGame = False
        self._exit = False



# need number of players
# need to assign troops to territories
