from enemy import Enemy

class babyelf(Enemy):
    #A new special ability
    def cry():
        print("wahh wahh")

#Overwrite taking damage
def take_damage(self, damage):
    print("Why are you attacking a baby? You Monster!!")
    return super().take_damage(damage)