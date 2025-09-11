from enemy import Enemy

class Goblin(Enemy):
    """
    This is our goblin blueprint 
    """
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def is_alive(self):
        return super().is_alive()

    def attack(self):
        return super().attack()

    def take_damage(self, damage):
        return super().take_damage(damage)

