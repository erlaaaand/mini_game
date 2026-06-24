from abc import abstractmethod
from items.item import Item

class Equipment(Item):
    @abstractmethod
    def get_attack_bonus(self): pass

    @abstractmethod
    def get_defense_bonus(self): pass