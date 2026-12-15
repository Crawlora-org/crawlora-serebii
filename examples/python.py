import os

from crawlora_serebii import SerebiiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SerebiiClient(api_key=api_key) as client:
    abilitydex_ability_list = client.abilitydex_ability_list()
    print('abilitydex_ability_list', abilitydex_ability_list)
    pokemongo_pokemon = client.pokemongo_pokemon(number='025')
    print('pokemongo_pokemon', pokemongo_pokemon)
