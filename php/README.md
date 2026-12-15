# Crawlora Serebii API client for PHP (`crawlora/serebii`)

This PHP package calls Crawlora's hosted Serebii API at `https://api.crawlora.net/api/v1`. It exposes 32 endpoints covering Pokédex entries, moves, abilities, items, and Pokémon GO events and guides. It does not call or scrape Serebii directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-php-pricing)

## Install

```sh
composer require crawlora/serebii
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Serebii\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("serebii-abilitydex-ability-list", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 32 API operations.

## Supported Serebii API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-serebii/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-serebii). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-serebii/blob/main/docs/usage.md).
