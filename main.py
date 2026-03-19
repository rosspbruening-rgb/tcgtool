import requests


tcg_data = requests.get(
    "https://db.ygoprodeck.com/api/v7/cardinfo.php?&startdate=2000-01-01&enddate=2002-08-23&dateregion=tcg"
)
data = tcg_data.json()
num_cards = 0

for d in range(len(data["data"])):
    attack_var = data["data"][d].get("atk")
    if attack_var != None and attack_var > 1000:
        num_cards += 1
        print(data["data"][d].get("name"))


print(f"The number of cards with greater than 1000 attack is {num_cards}!")
