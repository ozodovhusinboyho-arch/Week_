def cast_spell(players_db, spellbook, player_name, spell_name, power_level):
    if player_name not in players_db:
        raise KeyError("Player not found")
    if spell_name not in spellbook:
        raise KeyError("Unknown spell")
    if type(power_level) != int or power_level < 1:
        raise ValueError("Power level must be positive integer")

    player = players_db[player_name]
    spell = spellbook[spell_name]

    total_cost = power_level * spell["base_cost"]
    if player["class"] == spell["type"]:
        total_cost = total_cost / 2

    if player["mana"] < total_cost:
        raise ValueError("Not enough mana")

    player["mana"] = player["mana"] - total_cost
    return total_cost


def process_combat_turn(players_db, spellbook, action_list):
    total_mana = 0.0
    fizzled_spells = 0

    for action in action_list:
        player_name, spell_name, power_level = action
        try:
            cost = cast_spell(players_db, spellbook, player_name, spell_name, power_level)
            total_mana = total_mana + cost
        except Exception as e:
            print(f"Cast Failed for {player_name}: {e}")
            fizzled_spells = fizzled_spells + 1

    return {
        "total_mana_consumed": total_mana,
        "fizzled_spells": fizzled_spells
    }


spells = {
    "Fireball": {"base_cost": 10, "type": "Mage"},
    "Heal": {"base_cost": 5, "type": "Cleric"}
}

players = {
    "Gandalf": {"mana": 50.0, "class": "Mage"},
    "Aragorn": {"mana": 20.0, "class": "Warrior"}
}

actions = [
    ("Gandalf", "Fireball", 4),
    ("Aragorn", "Heal", 5),
    ("Legolas", "Arrow", 1),
    ("Gandalf", "IceBeam", 1),
    ("Gandalf", "Fireball", -1)
]

result = process_combat_turn(players, spells, actions)
print(result)
