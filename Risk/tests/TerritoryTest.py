

from GameBoard import GameBoard
from Territory import Territory
from Player import Player


def doSomeTest():

	gb = GameBoard()

	red = Player("red")
	green = Player("green")
	terryA = Territory("Alaska")

	terryA.addUnits(5, red)
	print(terryA.getStatusMessage())
	terryA.removeUnits(2)
	print(terryA.getStatusMessage())
	terryA.addUnits(1, green)
	terryA.removeUnits(3)
	print(terryA.getStatusMessage())
