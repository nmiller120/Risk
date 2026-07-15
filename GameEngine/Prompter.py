
from .GameState import GameState
from .GameBoard import GameBoard
from .Player import Player
from .Attack import Attack
from .Util import *

class Prompter:

    _gameState = None
    _gameBoard = None

    def __init__(self):
        self._gameState = GameState()
        self._gameBoard = GameBoard()

    def printIntro(self):  
        print("Welcome to Risk.")


    def printOptions(self):
        print("I don't know that one. I know these.")
        print(" - end game")
        print(" - get state")
        print(" - attack")
        print(" - get territories")
        print(" - help")
        print(" - start game")
        print(" - display map")
        
        
    def printTerritories(self):
        for elem in self.getGameBoard().getTerritories():
            print("Territory: %s; Player: %s; Units %s" % (elem.name, elem.player, elem.units))
    
    def printGameState(self):
        gameState = self._gameState

        if not gameState.inGame():
            print("Not in game.")
        else:
            print("In game.")

    def getGameBoard(self):
        return self._gameBoard

    def getGameState(self):
        return self._gameState

    def promptSetup(self):

        # get player count
        # player names
        # default to random placement

        readyToStart = False
        gameState = self._gameState
       
        while not readyToStart:
            numberOfPlayers = int(input("How many players: "))

            for x in range(numberOfPlayers):
                playerName = input("Enter a name for Player %s: " % (x + 1))
                gameState.addPlayer(playerName)

            x = 1
            for player in gameState.getPlayers():
                print("Player %s: %s" % (x, player.name))
                x += 1

            print("Placement Style: Random")

            response = input("Start game? (Y/n): ")

            if response.lower() == "y":
                readyToStart = True
                print("Starting game!")

            else:
                gameState.reset()
                print("Reseting game, please try again.")
                print("")
            

    def doAttackRound(self):
        gb = GameBoard()
        red = Player("red")
        blue = Player("blue")
        green = Player("green")
        players = [red, blue, green]


        # reinforce

        aTerr = gb.getTerritory("Central America") 
        aTerr.addUnits(6)

        dTerr = gb.getTerritory("Western United States")

        gb.printState()
        print("")

        # attack
        attackObj = Attack(aTerr, dTerr)

        while attackObj.inProgress():
            attackDice = input("Attack dice?: ")
            attackObj.doBattle(int(attackDice))

            if attackObj.inProgress():
                confirmation = input("Continue? (Y/n): ")

                if confirmation.lower() == "n":
                    attackObj.endAttack()
    
            while attackObj.isPendingOccupation():
                occupyCount = int(input("Occupying units?: "))

                if attackObj.isValidOccupyCount(occupyCount):
                    attackObj.occupyTerritory(occupyCount)
   
        print("")

        gb.printState()

    def displayMap(self):
        import pygame
        # Initialize Pygame
        pygame.init()
        # Set up the display
        window = pygame.display.set_mode((750, 520))
        # Load the SVG file into a Pygame surface
        surface = pygame.image.load('assets/risk_board.svg')
        # Main loop
        running = True
        while running:
           for event in pygame.event.get():
               if event.type == pygame.QUIT:
                   running = False
           # Clear the screen
           window.fill((255, 255, 255))
           # Draw the SVG surface
           window.blit(surface, (0, 0))
           # Update the display
           pygame.display.flip()
        # Quit Pygame
        pygame.quit()


    def handleInput(self, userInput):
        if userInput == "end game":
            self.getGameState().exitGame()
        elif userInput == "get state":
            self.printGameState()
        elif userInput == "attack":
             self.doAttackRound()
        elif userInput == "get territories":
            self.printTerritories()
        elif userInput == "help":
            self.printOptions()
        elif userInput == "start game":
            self.promptSetup()
        elif userInput == "display map":
            self.displayMap()
        else:
            print("Unknown command, type 'help' for available options.")

        print("")
            

