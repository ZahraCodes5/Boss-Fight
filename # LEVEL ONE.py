# welcome screen

print("Welcome to the Boss Fight!")

# Hero Name

player_name= "Pixel Knight"

print("player_name")

# starting stats

player_name = "Pixel Knight"
health = 100
coins = 0

print(player_name)
print(health)
print(coins)

# hidden treasure

gems = 5
gold = 10
total_treasure = gems + gold
print(f"Total treasure found: {total_treasure}")

# collecting coins

coins = coins + 1
print(f"Coins collected: {coins}")

# Damage

health = health - 15
print(f"Health after attack: {health}")

# potion making

health = health + 50
print(f"Health after potion: {health}")

# f string

print(f"Get ready, {player_name}!")


# stats report

health = 135
coins = 1

print(f"Status Report: Health is at {health} and you have {coins} coin.")

# store

sword_cost = 100
coins = coins - sword_cost
print(f"Sword bought! You have {coins} coins left.")

# battle calculation

strength = 10
weapon_power = 25
print(f"Attack launched with {strength + weapon_power} total power!")

#credits

enemies_defeated = 12
print(f"{player_name} finished the game with {health} health and defeated {enemies_defeated} enemies. Thanks for playing!")
