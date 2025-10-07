import requests

URL_monolith = "https://api.pokemonbattle.ru"
trainer_token = "TRAINER_TOKEN"
trainer_id = "TRAINER_ID"
pokemon_id = None

# get a list of trainers
def test_trainers_list():
    trainers_list = requests.get(url = f"{URL_monolith}/v2/trainers",
                                 data = {"trainer_id": f"{trainer_id}"})
    assert trainers_list.status_code == 200

# a creation of a new Pokemon
def test_create_pokemon():
    create_pokemon = requests.post(url = f"{URL_monolith}/v2/pokemons",
                                   headers = {"trainer_token": f"{trainer_token}",
                                            "Content-Type": "application/json"},
                                   json = {"name": "generate", "photo_id": "-1"})
    global pokemon_id
    pokemon_id = create_pokemon.json()["id"]
    assert create_pokemon.status_code == 201

# catch a Pokemon in pokeball
def test_catch_pokemon():
    catch_pokemon = requests.post(url = f"{URL_monolith}/v2/trainers/add_pokeball",
                                  headers = {"trainer_token": f"{trainer_token}",
                                           "Content-Type": "application/json"},
                                  json = {"pokemon_id": f"{pokemon_id}"})
    assert catch_pokemon.status_code == 200

# fight with another Pokemon
def test_fight():
    fight = requests.post(url = f"{URL_monolith}/v2/battle",
                          headers={"trainer_token": f"{trainer_token}",
                                   "Content-Type": "application/json"},
                          json = {"attacking_pokemon": f"{pokemon_id}",
                                  "defending_pokemon": "405802"})
    assert fight.status_code == 200