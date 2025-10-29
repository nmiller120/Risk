from Card import Card
from Logger import Logger
import random

class CardDeck:

    _drawPile = []
    _discardPile = []
    log = Logger("CardDeck")
    def __init__(self):

        pass
            

    def addToDrawPile(self, card):
        self._drawPile.append(card)
    
    def shuffle(self):
        if len(self._discardPile) > 0:
            self.log.debug("Shuffle.")
            random.shuffle(self._discardPile)
            while len(self._discardPile) > 0:
                self._drawPile.append(self._discardPile.pop())
        else:
            raise Exception("Unable to shuffle no cards in discard pile.")

    def drawCard(self):
        self.log.debug("Draw card.")
        if not self.needReshuffle():
            return self._drawPile.pop()
        else:
            self.shuffle()
            return self._drawPile.pop()

    def discard(self, card):
        self.log.debug("Discard card.")
        self._discardPile.append(card)

    def needReshuffle(self):
        if len(self._drawPile) <= 0:
            return True
        else:
            return False


