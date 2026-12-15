# Serebii API endpoint reference and client usage

This reference lists all 32 public Serebii API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/serebii`, `crawlora-serebii`, and `crawlora-serebii` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Serebii locally; Crawlora is independent from and not endorsed by Serebii or its owners.

The package tracks the public API contract revision `sha256:8133b1859b433ab47c328ba7af6a9392c7847d7aec60918a1ca9209fa2f18b8e` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `serebii`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `abilitydexAbility` | `abilitydex_ability` | `serebii.abilitydex_ability` | `GET /serebii/abilitydex/ability` | `ability` (query, required) | Read a Serebii AbilityDex page |
| `abilitydexAbilityList` | `abilitydex_ability_list` | `serebii.abilitydex_ability_list` | `GET /serebii/abilitydex/ability-list` | — | List the abilities in Serebii's AbilityDex |
| `attackdexMove` | `attackdex_move` | `serebii.attackdex_move` | `GET /serebii/attackdex/move` | `edition` (query, required; values: `rby`, `gs`, `rs`, `dp`, `bw`, `xy`, `sm`, `swsh`, `sv`, `champions`), `move` (query, required) | Read a Serebii AttackDex move page |
| `attackdexMoveList` | `attackdex_move_list` | `serebii.attackdex_move_list` | `GET /serebii/attackdex/move-list` | `edition` (query, required; values: `rby`, `gs`, `rs`, `dp`, `bw`, `xy`, `sm`, `swsh`, `sv`, `champions`) | List the moves in a Serebii AttackDex edition |
| `itemdexItem` | `itemdex_item` | `serebii.itemdex_item` | `GET /serebii/itemdex/item` | `item` (query, required) | Read a Serebii ItemDex page |
| `itemdexItemList` | `itemdex_item_list` | `serebii.itemdex_item_list` | `GET /serebii/itemdex/item-list` | — | List the items in Serebii's ItemDex |
| `news` | `news` | `serebii.news` | `GET /serebii/news` | `month` (query, optional), `date` (query, optional) | Read Serebii news posts |
| `pokedexPokemon` | `pokedex_pokemon` | `serebii.pokedex_pokemon` | `GET /serebii/pokedex/pokemon` | `edition` (query, required; values: `rby`, `gs`, `rs`, `dp`, `bw`, `xy`, `sm`, `swsh`, `sv`, `champions`), `pokemon` (query, required) | Read a Serebii Pokédex species page |
| `pokedexPokemonList` | `pokedex_pokemon_list` | `serebii.pokedex_pokemon_list` | `GET /serebii/pokedex/pokemon-list` | `edition` (query, required; values: `rby`, `gs`, `rs`, `dp`, `bw`, `xy`, `sm`, `swsh`, `sv`, `champions`) | List the species in a Serebii Pokédex edition |
| `pokemongoEggs` | `pokemongo_eggs` | `serebii.pokemongo_eggs` | `GET /serebii/pokemongo/eggs` | — | Read Serebii Pokémon GO egg pools |
| `pokemongoEventCategories` | `pokemongo_event_categories` | `serebii.pokemongo_event_categories` | `GET /serebii/pokemongo/event-categories` | — | List Serebii Pokémon GO event category pages |
| `pokemongoEventDetailCommunityDay` | `pokemongo_event_detail_community_day` | `serebii.pokemongo_event_detail_community_day` | `GET /serebii/pokemongo/communityday/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO Community Day page |
| `pokemongoEventDetailGlobal` | `pokemongo_event_detail_global` | `serebii.pokemongo_event_detail_global` | `GET /serebii/pokemongo/events/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO global event page |
| `pokemongoEventDetailHatchDay` | `pokemongo_event_detail_hatch_day` | `serebii.pokemongo_event_detail_hatch_day` | `GET /serebii/pokemongo/hatchday/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO Hatch Day page |
| `pokemongoEventDetailIncenseDay` | `pokemongo_event_detail_incense_day` | `serebii.pokemongo_event_detail_incense_day` | `GET /serebii/pokemongo/incenseday/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO Incense Day page |
| `pokemongoEventDetailMaxBattleDay` | `pokemongo_event_detail_max_battle_day` | `serebii.pokemongo_event_detail_max_battle_day` | `GET /serebii/pokemongo/maxbattleday/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO Max Battle Day page |
| `pokemongoEventDetailRaidDay` | `pokemongo_event_detail_raid_day` | `serebii.pokemongo_event_detail_raid_day` | `GET /serebii/pokemongo/raidday/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO Raid Day page |
| `pokemongoEventDetailRealLife` | `pokemongo_event_detail_real_life` | `serebii.pokemongo_event_detail_real_life` | `GET /serebii/pokemongo/reallifeevents/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO real-life event page |
| `pokemongoEventDetailResearchDay` | `pokemongo_event_detail_research_day` | `serebii.pokemongo_event_detail_research_day` | `GET /serebii/pokemongo/limitedresearchday/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO Research Day page |
| `pokemongoEventDetailTicket` | `pokemongo_event_detail_ticket` | `serebii.pokemongo_event_detail_ticket` | `GET /serebii/pokemongo/ticketevents/{filename}` | `filename` (path, required) | Get a Serebii Pokémon GO ticket event page |
| `pokemongoEventOnlyMoves` | `pokemongo_event_only_moves` | `serebii.pokemongo_event_only_moves` | `GET /serebii/pokemongo/event-only-moves` | — | List Serebii Pokémon GO event-only move tables |
| `pokemongoEventOnlyResearch` | `pokemongo_event_only_research` | `serebii.pokemongo_event_only_research` | `GET /serebii/pokemongo/event-only-research` | — | List Serebii Pokémon GO event-only field research |
| `pokemongoEvents` | `pokemongo_events` | `serebii.pokemongo_events` | `GET /serebii/pokemongo/events` | `category` (query, required; values: `events.shtml`, `reallifeevents.shtml`, `ticketevents.shtml`, `communityday.shtml`, `raidday.shtml`, `maxbattleday.shtml`, `incenseday.shtml`, `limitedresearchday.shtml`, `hatchday.shtml`) | List events from a Serebii Pokémon GO category page |
| `pokemongoPage` | `pokemongo_page` | `serebii.pokemongo_page` | `GET /serebii/pokemongo/page` | `page` (query, required; values: `backgrounds`, `buddy`, `evolution`, `exclusives`, `fieldresearch`, `gobattleleague`, `items`, `masterworkresearch`, `maxbattles`, `medals`, `megaevolution`, `moves`, `seasons`, `shadowpokemon`, `shiny`, `specialresearch`, `stickers`, `teamgorockettakeovers`, `tms`, `todaysviewresearch`, `weather`) | Read a Serebii Pokémon GO list page |
| `pokemongoPokemon` | `pokemongo_pokemon` | `serebii.pokemongo_pokemon` | `GET /serebii/pokemongo/pokemon` | `number` (query, required) | Read a Serebii Pokémon GO Pokédex page |
| `pokemongoPokemonList` | `pokemongo_pokemon_list` | `serebii.pokemongo_pokemon_list` | `GET /serebii/pokemongo/pokemon-list` | — | List the species in Serebii's Pokémon GO Pokédex |
| `pokemongoRaidBosses` | `pokemongo_raid_bosses` | `serebii.pokemongo_raid_bosses` | `GET /serebii/pokemongo/raid-bosses` | — | Read Serebii Pokémon GO current raid bosses |
| `pokemongoSpotlightHours` | `pokemongo_spotlight_hours` | `serebii.pokemongo_spotlight_hours` | `GET /serebii/pokemongo/spotlight-hours` | — | List Serebii Pokémon GO Spotlight Hour archive rows |
| `pokemongoTeamGoRocket` | `pokemongo_team_go_rocket` | `serebii.pokemongo_team_go_rocket` | `GET /serebii/pokemongo/team-go-rocket` | — | Read Serebii's Pokémon GO Team GO Rocket page |
| `pokemongoUnownEvents` | `pokemongo_unown_events` | `serebii.pokemongo_unown_events` | `GET /serebii/pokemongo/unown-events` | — | List Serebii Pokémon GO Unown event locations |
| `scarletvioletTeraRaidEvents` | `scarletviolet_tera_raid_events` | `serebii.scarletviolet_tera_raid_events` | `GET /serebii/scarletviolet/tera-raid-events` | — | Read Serebii's Scarlet & Violet Tera Raid Battle events |
| `serialCodes` | `serial_codes` | `serebii.serial_codes` | `GET /serebii/serial-codes` | `game` (query, required; values: `scarletviolet`, `legendsz-a`, `pokemonchampions`, `pokemonpokopia`, `swordshield`, `brilliantdiamondshiningpearl`, `legendsarceus`, `letsgopikachueevee`, `ultrasunultramoon`, `sunmoon`, `xy`) | Read a game's Serebii serial code events |

## Client forms

- JavaScript: import `SerebiiClient` (also exported as `Client`) from `@crawlora-org/serebii`; use `new SerebiiClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `SerebiiClient` (also exported as `Client`) from `crawlora_serebii`; use `with SerebiiClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncSerebiiClient`, used with `async with` and `await`.
- Rust: add `crawlora-serebii` with Cargo; import `Client` and the generated operation parameter struct, then call `client.serebii.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-serebii/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
