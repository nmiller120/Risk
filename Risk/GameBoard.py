

import json
from Player import Player
from Territory import Territory
from Card import Card
from CardDeck import CardDeck
from Logger import Logger
import random

class GameBoard:
    _territories = []
    _adjacencyMatrix = []
    _cardDeck = None
    log = Logger("GameBoard")

    def __init__(self, path = None):
        if path is None:
            path = 'model/territories.json'

        if self.load(path):
            
            self._cardDeck = CardDeck()
            x = 0
            for i in self._territories:
                # build adjacency matrix
                adjRow = []
                for j in self._territories:
                    if j.isAdjacent(i):
                        adjRow.append(1)
                    else:
                        adjRow.append(0)
                self._adjacencyMatrix.append(adjRow)

                # build deck of cards
                newCard = Card(territory = i, icon = "infantry")
                self._cardDeck.addToDrawPile(newCard)
                x += 1
        else:
            raise Exception("Error loading territories.")

    def reset(self):
        self._cardDeck.shuffle()
        self.emptyBoard()
    
    def emptyBoard(self):
        for t in self.getTerritories():
            t.emptyUnits()

    def load(self, filepath):
        success = False
        with open(filepath, 'r') as file: 
           
            for elem in json.load(file):
                if elem["player"] is None:
                    newPlayer = None
                else:
                    newPlayer = Player(elem["player"])

                newTerritory = Territory(
                    name = elem["name"],
                    units = elem["units"],
                    player = newPlayer,
                    adjacent = elem["adjacent"]
                )
                self._territories.append(newTerritory)
            
            success = True
        
        return success

    def store(self, path):
        ret = []
        for t in self.getTerritories():
            ret.append({
                "name": t.getName(),
                "units": t.getUnits(),
                "player": t.getPlayerName(),
                "adjacent": t.getAdjacentNames()
                })

        # Open a file in write mode
        with open(path, "w") as file:
            # Write a string to the file
            file.write(json.dumps(ret))
        
    def getCardDeck(self):
        return self._cardDeck

    def getPlayerStatusMessage(self, player):
        unitCount = 0
        terrCount = 0

        for t in self.getTerritories():
            if t.whoOwns().name == player.name:
                terrCount += 1
                unitCount += t.units
        
        return "Player: %s; %s Units; %s: Territories" % (player.name, unitCount, terrCount)

    def isTerritoryAndExistsException(self, territory):
        if not isinstance(territory, Territory):
            raise Exception("1st arg must be Territory.")
        elif not self.territoryExists(territory):
            raise Exception("Territory: '%s' does not exist." % territory.name)

    def getAdjacentTerritories(self, territory): 
        self.isTerritoryAndExistsException(territory)

        index = None
        x = 0
        for elem in self._territories:
            if elem.name == territory.name:
                index = x
            x += 1
        
        x = 0
        adjacentVerticies = []
        for elem in self._adjacencyMatrix[index]:
            if elem == 1:
                adjacentVerticies.append(self._territories[x])
            x += 1
        return adjacentVerticies

    def territoryExists(self, territory):

        if not isinstance(territory, Territory):
            raise Exception("1st argument must be a Territory.")

        if territory.name in self.getTerritoryNames():
            return True
        else:
            return False

    def getTerritories(self):
        return self._territories

    def getTerritory(self, territoryName):
        for t in self.getTerritories():
            if t.name == territoryName:
                return t

        return None

    def getTerritoryNames(self):
        ret = []
        for elem in self._territories:
            ret.append(elem.name)
        return ret

    def allTerritoriesClaimed(self):
        for t in self.getTerritories():
            if not t.isOwned():
                return False
        return True

    def getUnclaimedTerritories(self):
        ret = []
        for t in self.getTerritories():
            if not t.isOwned():
                ret.append(t)
        return ret

    def claimTerritory(self, territory, player):
        for t in self.getTerritories():
            if t.name == territory.name:
                t.claim(player)


    def playersHaveUnits(players):
        for player in players:
            if player.hasUnits():
                return True
        return False

    def getTerritoriesForPlayer(self, player):
        ret = []
        for t in self.getTerritories():
            if t.whoOwns().name == player.name:
                ret.append(t)
        return ret

    def claimTerritoriesRandom(self, players, initialReinforcements):
        for player in players:
            player.setUnitCount(initialReinforcements)

        i = 0
        while not self.allTerritoriesClaimed():
            thisCard = self.getCardDeck().drawCard()
            self.claimTerritory(thisCard.getTerritory(), players[i])
            self.getCardDeck().discard(thisCard)
            i = (i + 1) % len(players)
            
        i = 0
        while GameBoard.playersHaveUnits(players):
            player = players[i]
            if player.hasUnits():
                units = player.removeUnits(1)
                territory = random.choice(self.getTerritoriesForPlayer(player))
                territory.addUnits(units)
            i = (i + 1) % len(players)

    def printState(self):
        for t in self.getTerritories():
            print(t.getStatusMessage())

        print("")
        print("")


