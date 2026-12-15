# crawlora-serebii — Serebii API client for Python

Python client for Crawlora's hosted Serebii API. It exposes 32 API endpoints covering Pokédex entries, moves, abilities, items, and Pokémon GO events and guides. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-python-homepage); the package does not run a browser or scrape
Serebii locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Serebii or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-python-pricing)

## Install

```sh
python -m pip install crawlora-serebii
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_serebii import SerebiiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SerebiiClient(api_key=api_key) as client:
    result_1 = client.abilitydex_ability_list()
    print(result_1)
    result_2 = client.pokemongo_pokemon(number='025')
    print(result_2)
```

The package also exports `Client` as an alias for `SerebiiClient`. Operation
methods are available directly in snake_case and through the `serebii`
group. The async package client is `AsyncSerebiiClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-serebii/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-serebii/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_serebii import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.abilitydex_ability_list()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-serebii/blob/main/examples/python.py) for a complete usage example.

## Supported Serebii API endpoints

This package exposes every route below through direct snake_case methods and the `serebii` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-serebii/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/serebii/abilitydex/ability` | `serebii-abilitydex-ability` | Read a Serebii AbilityDex page |
| `GET` | `/serebii/abilitydex/ability-list` | `serebii-abilitydex-ability-list` | List the abilities in Serebii's AbilityDex |
| `GET` | `/serebii/attackdex/move` | `serebii-attackdex-move` | Read a Serebii AttackDex move page |
| `GET` | `/serebii/attackdex/move-list` | `serebii-attackdex-move-list` | List the moves in a Serebii AttackDex edition |
| `GET` | `/serebii/itemdex/item` | `serebii-itemdex-item` | Read a Serebii ItemDex page |
| `GET` | `/serebii/itemdex/item-list` | `serebii-itemdex-item-list` | List the items in Serebii's ItemDex |
| `GET` | `/serebii/news` | `serebii-news` | Read Serebii news posts |
| `GET` | `/serebii/pokedex/pokemon` | `serebii-pokedex-pokemon` | Read a Serebii Pokédex species page |
| `GET` | `/serebii/pokedex/pokemon-list` | `serebii-pokedex-pokemon-list` | List the species in a Serebii Pokédex edition |
| `GET` | `/serebii/pokemongo/communityday/{filename}` | `serebii-pokemongo-event-detail-community-day` | Get a Serebii Pokémon GO Community Day page |
| `GET` | `/serebii/pokemongo/eggs` | `serebii-pokemongo-eggs` | Read Serebii Pokémon GO egg pools |
| `GET` | `/serebii/pokemongo/event-categories` | `serebii-pokemongo-event-categories` | List Serebii Pokémon GO event category pages |
| `GET` | `/serebii/pokemongo/event-only-moves` | `serebii-pokemongo-event-only-moves` | List Serebii Pokémon GO event-only move tables |
| `GET` | `/serebii/pokemongo/event-only-research` | `serebii-pokemongo-event-only-research` | List Serebii Pokémon GO event-only field research |
| `GET` | `/serebii/pokemongo/events` | `serebii-pokemongo-events` | List events from a Serebii Pokémon GO category page |
| `GET` | `/serebii/pokemongo/events/{filename}` | `serebii-pokemongo-event-detail-global` | Get a Serebii Pokémon GO global event page |
| `GET` | `/serebii/pokemongo/hatchday/{filename}` | `serebii-pokemongo-event-detail-hatch-day` | Get a Serebii Pokémon GO Hatch Day page |
| `GET` | `/serebii/pokemongo/incenseday/{filename}` | `serebii-pokemongo-event-detail-incense-day` | Get a Serebii Pokémon GO Incense Day page |
| `GET` | `/serebii/pokemongo/limitedresearchday/{filename}` | `serebii-pokemongo-event-detail-research-day` | Get a Serebii Pokémon GO Research Day page |
| `GET` | `/serebii/pokemongo/maxbattleday/{filename}` | `serebii-pokemongo-event-detail-max-battle-day` | Get a Serebii Pokémon GO Max Battle Day page |
| `GET` | `/serebii/pokemongo/page` | `serebii-pokemongo-page` | Read a Serebii Pokémon GO list page |
| `GET` | `/serebii/pokemongo/pokemon` | `serebii-pokemongo-pokemon` | Read a Serebii Pokémon GO Pokédex page |
| `GET` | `/serebii/pokemongo/pokemon-list` | `serebii-pokemongo-pokemon-list` | List the species in Serebii's Pokémon GO Pokédex |
| `GET` | `/serebii/pokemongo/raid-bosses` | `serebii-pokemongo-raid-bosses` | Read Serebii Pokémon GO current raid bosses |
| `GET` | `/serebii/pokemongo/raidday/{filename}` | `serebii-pokemongo-event-detail-raid-day` | Get a Serebii Pokémon GO Raid Day page |
| `GET` | `/serebii/pokemongo/reallifeevents/{filename}` | `serebii-pokemongo-event-detail-real-life` | Get a Serebii Pokémon GO real-life event page |
| `GET` | `/serebii/pokemongo/spotlight-hours` | `serebii-pokemongo-spotlight-hours` | List Serebii Pokémon GO Spotlight Hour archive rows |
| `GET` | `/serebii/pokemongo/team-go-rocket` | `serebii-pokemongo-team-go-rocket` | Read Serebii's Pokémon GO Team GO Rocket page |
| `GET` | `/serebii/pokemongo/ticketevents/{filename}` | `serebii-pokemongo-event-detail-ticket` | Get a Serebii Pokémon GO ticket event page |
| `GET` | `/serebii/pokemongo/unown-events` | `serebii-pokemongo-unown-events` | List Serebii Pokémon GO Unown event locations |
| `GET` | `/serebii/scarletviolet/tera-raid-events` | `serebii-scarletviolet-tera-raid-events` | Read Serebii's Scarlet & Violet Tera Raid Battle events |
| `GET` | `/serebii/serial-codes` | `serebii-serial-codes` | Read a game's Serebii serial code events |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
