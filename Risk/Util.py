

def rollDie():
    import random
    return random.randint(1, 6)

def battle(attackDice, defenceDice):
    """
        Returns the number of hits the attacker takes and 
        the number of hits the defender takes in a tuple.

        attackDice (int) count of dice (1-3)
        defenceDice (int) count of dice (1-2)

        return tuple<int>
    """
    attackers = []

    for x in range(attackDice):
        attackers.append(rollDie())

    defenders = []
    for x in range(defenceDice):
        defenders.append(rollDie())

    attackers.sort(reverse=True)
    defenders.sort(reverse=True)
    

    print("Attack dice: %s" % attackers)
    print("Defence dice: %s" % defenders)


    attackerHits = 0
    defenderHits = 0

    for x in range(len(defenders)):
        attackValue = attackers[x]
        defenceValue = defenders[x]

        if attackValue > defenceValue:
            attackerHits += 1
        else:
            defenderHits += 1

    return (attackerHits, defenderHits)

def simulateBattle(attackers, defenders):

    battleOver = False

    while not battleOver:

        print("Attackers have {x}".format(x = attackers))
        print("Defenders have {x}".format(x = defenders))

        attackersThisRound = 3 if attackers >= 3 else attackers
        defendersThisRound = 2 if defenders >= 2 else defenders

        print("{a} attackers fighting {d} defenders.".format(
            d=defendersThisRound,
            a=attackersThisRound)
        )
        attackerHits, defenderHits = battle(attackersThisRound, defendersThisRound)

        print("Attacker scores %s hits against defender." % attackerHits)
        print("Defender scores %s hits against attacker." % defenderHits)
        attackers -= defenderHits
        defenders -= attackerHits

        if attackers <= 0 or defenders <= 0:
            battleOver = True


    print("Battle over! %s attackers and %s defenders remaining." % (attackers, defenders))
