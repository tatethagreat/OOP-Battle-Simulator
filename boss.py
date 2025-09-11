from enemy import Enemy
import random
class Prince(Enemy):
    def __init__(self, name):
        super().__init__(name)
        self.name = name
        self.health = 1000
        self.attack_power = 200

    def attack(self):
        return random.randint(1, self.attack_power)

    def receive_damage(self, damage):
        self.health -= damage
        if self.health <= 200:
            self.attack_power = 2000

    def is_alive(self):
        return self.health > 0