from items.equipment import Equipment

class Weapon(Equipment):
    def __init__(self, name, attack):
        super().__init__(name)
        self.attack = attack

    def get_attack_bonus(self): return self.attack
    def get_defense_bonus(self): return 0