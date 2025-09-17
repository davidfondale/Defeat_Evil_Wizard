import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power, has_special_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.has_special_power = has_special_power
        self.damage = 0
        
    def attack(self, opponent):
        self.damage = random.randint(0, self.attack_power)
        opponent.health -= self.damage 
        print(f"{self.name} attacks {opponent.name} for {self.damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
            
    def heal(self):
        percentage = random.randint(0, 4) / 20
        regen = round(percentage * self.max_health)
        if self.health + regen <= self.max_health:
            self.health += regen
        else: 
            self.health = self.max_health
        print(f"{self.name} regenerates health! Current health: {self.health}")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}, Attack Power: {self.attack_power}, Has Special Abilities: {self.has_special_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25, has_special_power=False)
        
# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35, has_special_power=False)

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15, has_special_power=False)

    def regenerate(self):
        regen = random.randint(0, 5)
        if self.health + regen <= self.max_health:
            self.health += regen
        else:
            self.health = self.max_health
        print(f"{self.name} regenerates health! Current health: {self.health}")

# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=160, attack_power=10, has_special_power=True)
              
    def spec_abil_offensive(self, opponent):
        percentage = random.randint(0, 4) / 20
        bonus_damage = round(percentage * self.damage)
        opponent.health -= bonus_damage
        print(f"Double arrow attack inflicts {bonus_damage} additional damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")    
    
    def spec_abil_defensive(self, opponent):
        percentage = random.randint(0, 5) / 20
        reduction = round(percentage * opponent.damage)
        self.health += reduction
        net = opponent.damage - reduction
        print(f"{self.name} evades the attack, reducing the damage by {reduction} for net damage of {net}")
        print(f"{self.name}'s current health: {self.health}")

# Create Paladin class 
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=90, attack_power=50, has_special_power=True)
        
    def spec_abil_offensive(self, opponent):
        percentage = random.randint(0, 2) / 20
        bonus_damage = round(percentage * self.damage)
        opponent.health -= bonus_damage
        print(f"Holy Strike attack inflicts {bonus_damage} additional damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
            
    def spec_abil_defensive(self, opponent):
        reduction = random.randint(0, opponent.damage)
        self.health += reduction
        net = opponent.damage - reduction
        print(f"{self.name} uses the Divine Sheild, reducing the damage by {reduction} for net damage of {net}")
        print(f"{self.name}'s current health: {self.health}")
  

def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
                special = random.randint(1, 2)
                if special == 1 and player.has_special_power == True:
                    player.attack(wizard)
                    player.spec_abil_offensive(wizard)
                elif special == 2 and player.has_special_power == True:
                    player.attack(wizard)
                    wizard.attack(player)
                    player.spec_abil_defensive(wizard)
                else:
                    print("Your character class doesn't have any special abilities")  
                    continue          
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"{wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()