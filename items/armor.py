from items.equipment import Equipment

class Armor(Equipment):
    def __init__(self, name, defense):
        super().__init__(name)
        self.defense = defense

    def get_attack_bonus(self): return 0
    def get_defense_bonus(self): return self.defense