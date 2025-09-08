import random
from goblin import Goblin
from hero import Hero
from enemy import Enemy

def main():
    print("Welcome to the Battle Arena!")
    print("༼ ᓄºل͟º ༽ᓄ   ᕦ(ò_óˇ)ᕤ")
    # Create a hero
    hero = Hero("Aragorn")

    # Create goblins ༼ ºل͟º ༽ ༼ ºل͟º ༽ ༼ ºل͟º ༽
<<<<<<< Updated upstream
<<<<<<< Updated upstream
    goblins = [Goblin(f"Goblin {i+1}") for i in range(3)]

=======
    goblins = [Goblin(f"Barrel Goblin {i+1}", "green") for i in range(3)]
    boss=Enemy("Goblin King")
>>>>>>> Stashed changes
=======
    goblins = [Goblin(f"Barrel Goblin {i+1}", "green") for i in range(3)]
    boss=Enemy("Goblin King")
>>>>>>> Stashed changes
    # Keep track of how many goblins were defeated
    defeated_goblins = 0

    # Battle Loop 
    while hero.is_alive() and any(Enemy.is_alive() for goblin in goblins):
        print("\nNew Round!")
        # Hero's turn to attack
        target_goblin = random.choice([goblin for goblin in goblins if goblin.is_alive()])
        damage = hero.strike()
        print(f"Hero attacks {target_goblin.name} for {damage} damage!")
        target_goblin.take_damage(damage)

        # Check if the target goblin was defeated
        if not target_goblin.is_alive():
            defeated_goblins += 1
            print(f"{target_goblin.name} has been defeated!")

        # Goblins' turn to attack
        for goblin in goblins:
            if goblin.is_alive():
                damage = goblin.attack()
<<<<<<< Updated upstream
<<<<<<< Updated upstream
                print(f"{goblin.name} attacks hero for {damage} damage!")
                hero.receive_damage(damage)

    # Determine outcome
    if hero.is_alive():
        print(f"\nThe hero has defeated all the goblins! ༼ ᕤ◕◡◕ ༽ᕤ")
=======
                print(f"{goblin.name} attacks Miner for {damage} damage!")


    if hero.is_alive():
        print(f"\nThe Miner has defeated all the goblins! ༼ ᕤ◕◡◕ ༽ᕤ")

    # Determine outcome
    if hero.is_alive():
=======
                print(f"{goblin.name} attacks Miner for {damage} damage!")


    if hero.is_alive():
        print(f"\nThe Miner has defeated all the goblins! ༼ ᕤ◕◡◕ ༽ᕤ")

    # Determine outcome
    if hero.is_alive():
>>>>>>> Stashed changes
        print("Time for the boss fight!")
        boss=boss("Prince")
        while hero.is_alive() and boss.is_alive():
            damage = hero.strike()
            print(f"Miner attacks {boss.name} for {damage} damage!")
            boss.take_damage(damage)
            damage = boss.attack()
            print(f"{boss.name} attacks Miner for {damage} damage!")

            if not boss.is_alive():
                print(f"{boss.name} has been defeated! You are victorious! (ง'̀-'́)ง")
                break

            # Boss attacks hero
            damage = boss.attack()
            print(f"{boss.name} attacks Miner for {damage} damage!")
            hero.receive_damage(damage)
<<<<<<< Updated upstream
>>>>>>> Stashed changes
=======
>>>>>>> Stashed changes
    else:
        print(f"\nThe hero has been defeated. Game Over. (｡•́︿•̀｡)")

    # Final tally of goblins defeated
    print(f"\nTotal goblins defeated: {defeated_goblins} / {len(goblins)}")
<<<<<<< Updated upstream
=======
    print(hero.name + " Health:", hero.health)
    print("This is why we Clash!")
>>>>>>> Stashed changes

if __name__ == "__main__":
    main()
