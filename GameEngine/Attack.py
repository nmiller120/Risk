import random
from .Logger import Logger

class Attack:
    _attacker = None
    _defender = None
    _attackInProgress = False
    _appendingOccupation = False
    _unitsCommited = None
    log = Logger("Attack")

    def __init__(self, attackingTerritory, defendingTerritory):
        self._attacker = attackingTerritory
        self._defender = defendingTerritory
        self._attackInProgress = True
        self._pendingOccupation = False

        self.log.debug("%s [%s Unit(s)] attacking %s [%s Unit(s)]" % (
            self._attacker.name,
            self._attacker.units,
            self._defender.name,
            self._defender.units
            ))

    def rollDie():
        return random.randint(1, 6)

    def inProgress(self):
        return self._attackInProgress

    def isPendingOccupation(self):
        return self._pendingOccupation

    def doBattle(self, inputAttackDice = 3):
        """
            attackDice (int) count of dice (1-3)
        """
        self.log.debug("Attacker units: %s" % self._attacker.units)
        self.log.debug("Defender units: %s" % self._defender.units)
        
        attackers = []

        defenderUnits = self._defender.getUnits()
        attackerUnits = self._attacker.getUnits()

        if (attackerUnits - 1) < inputAttackDice:

            attackDice = attackerUnits - 1
            self.log.debug("Attacker didn't have %s units, attacking with %s." % (inputAttackDice, attackDice))

        else:
            attackDice = inputAttackDice
            self.log.debug("Attacker attacking with %s units." % attackDice)

        if defenderUnits <= 0:
            self._attackInProgress = False
        elif defenderUnits < 2:
            defenceDice = defenderUnits
        else:
            defenceDice = 2


        for x in range(attackDice):
            attackers.append(Attack.rollDie())

        defenders = []
        for x in range(defenceDice):
            defenders.append(Attack.rollDie())

        attackers.sort(reverse=True)
        defenders.sort(reverse=True)
    

        self.log.debug("Attack dice: %s" % attackers)
        self.log.debug("Defence dice: %s" % defenders)


        attackerHits = 0
        defenderHits = 0

        for x in range(min(len(defenders), len(attackers))):
            attackValue = attackers[x]
            defenceValue = defenders[x]

            if attackValue > defenceValue:
                attackerHits += 1
            else:
                defenderHits += 1

        
        self.log.debug("Attacker scores %s hits against defender." % attackerHits)
        self.log.debug("Defender scores %s hits against attacker." % defenderHits)

        self._attacker.removeUnits(defenderHits)
        self._defender.removeUnits(attackerHits)

        self.log.debug("Attacker units: %s" % self._attacker.units)
        self.log.debug("Defender units: %s" % self._defender.units)

        if not self._attacker.canAttack():
            self._attackInProgress = False
            self.log.debug("Battle over, attacker out of units.")

        elif self._defender.isEmpty():
            self._pendingOccupation = True
            self._attackInProgress = False
            self._unitsCommited = attackDice
            self.log.debug("Victory! Defender out of units. Attacker has %s units commited, %s units available." % 
                           (self.getAttackersCommited(), self.getAttackersAvailable()))

    def occupyTerritory(self, units):
        if not self._pendingOccupation:
            raise Exception("The territory cannot be taken if the attacker hasn't won the battle.")
        elif units < self._unitsCommited:
            raise Exception("The attacker must take the territory with at least %s units." % self._unitsCommited)
        elif units > (self._attacker.units - 1):
            raise Exception("The attacker only has %s units available to occupy the territory." % (self._attacker.units - 1))
        
        self.log.debug("Attacker occupies territory with %s units." % units)
        self._defender.addUnits(units, player = self._attacker.player)
        self._attacker.removeUnits(units)

        self._pendingOccupation = False

    def getAttackersCommited(self):
        return self._unitsCommited

    def getAttackersAvailable(self):
        return self._attacker.units - 1

    def isValidOccupyCount(self, occupyCount):
        commited = self.getAttackersCommited()
        available = self.getAttackersAvailable()
        if not self.isPendingOccupation():
            return False
        elif occupyCount < commited:
            self.log.debug("Attacker has %s units commited, %s units available." % (commited, available))
            return False
        elif occupyCount > available:
            self.log.debug("Attacker has %s units commited, %s units available." % (commited, available))
            return False
        else:
            return True

    def endAttack(self):
        self._attackInProgress = False



    