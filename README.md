# Serebii clients for Crawlora

Official Crawlora client packages for the hosted Serebii API. Access 32 API endpoints covering Pokédex entries, moves, abilities, items, and Pokémon GO events and guides from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Serebii locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Serebii or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/serebii`](javascript/README.md)
- Python: [`crawlora-serebii`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-serebii`](go.mod)
- Ruby: [`crawlora-serebii`](ruby/README.md)
- Java: [`net.crawlora:crawlora-serebii:0.1.0`](java/README.md)
- PHP: [`crawlora/serebii`](php/README.md)
- Rust: [`crawlora-serebii`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 32 selected public Serebii API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
