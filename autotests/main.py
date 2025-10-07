import requests

URL_monolith = "https://api.pokemonbattle.ru"
trainer_token = "TRAINER_TOKEN"

# a creation of a new Pokemon
create_pokemon = requests.post(url = f"{URL_monolith}/v2/pokemons",
                               headers = {"trainer_token": f"{trainer_token}",
                                          "Content-Type": "application/json"},
                               json = {"name": "generate", "photo_id": "-1"})
print(create_pokemon.status_code, create_pokemon.json())
pokemon_id = create_pokemon.json()["id"]

# a changing a Pokemon's name
change_name = requests.patch(url = f"{URL_monolith}/v2/pokemons",
                             headers = {"trainer_token": f"{trainer_token}",
                                        "Content-Type": "application/json"},
                             json = {"pokemon_id": f"{pokemon_id}", "name": "Новое имя"})
print(change_name.status_code, change_name.json())

# catch a Pokemon in pokeball
catch_pokemon = requests.post(url = f"{URL_monolith}/v2/trainers/add_pokeball",
                              headers = {"trainer_token": f"{trainer_token}",
                                        "Content-Type": "application/json"},
                              json = {"pokemon_id": f"{pokemon_id}"})
print(catch_pokemon.status_code, catch_pokemon.json())