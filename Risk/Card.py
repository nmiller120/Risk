

class Card:

    territory = None
    icon = None
    def __init__(self, territory = None, icon = None):
        self.territory = territory
        self.icon = icon

    def getTerritory(self):
        return self.territory

    def getDescription(self):
        return "%s - %s" % (self.territory.name, self.icon)
