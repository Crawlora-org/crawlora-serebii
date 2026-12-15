# Crawlora Serebii Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `32`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| serebii | `serebii.abilitydex_ability` | `serebii-abilitydex-ability` | `GET /serebii/abilitydex/ability` | `ability` (query String required) | `ApiKeyAuth` | `SerebiiAbilitydexAbilityResponse` |  |
| serebii | `serebii.abilitydex_ability_list` | `serebii-abilitydex-ability-list` | `GET /serebii/abilitydex/ability-list` | none | `ApiKeyAuth` | `SerebiiAbilitydexAbilityListResponse` |  |
| serebii | `serebii.attackdex_move` | `serebii-attackdex-move` | `GET /serebii/attackdex/move` | `edition` (query String enum{rby, gs, rs, dp, bw, xy, sm, swsh, sv, champions} required)<br>`move` (query String required) | `ApiKeyAuth` | `SerebiiAttackdexMoveResponse` |  |
| serebii | `serebii.attackdex_move_list` | `serebii-attackdex-move-list` | `GET /serebii/attackdex/move-list` | `edition` (query String enum{rby, gs, rs, dp, bw, xy, sm, swsh, sv, champions} required) | `ApiKeyAuth` | `SerebiiAttackdexMoveListResponse` |  |
| serebii | `serebii.itemdex_item` | `serebii-itemdex-item` | `GET /serebii/itemdex/item` | `item` (query String required) | `ApiKeyAuth` | `SerebiiItemdexItemResponse` |  |
| serebii | `serebii.itemdex_item_list` | `serebii-itemdex-item-list` | `GET /serebii/itemdex/item-list` | none | `ApiKeyAuth` | `SerebiiItemdexItemListResponse` |  |
| serebii | `serebii.news` | `serebii-news` | `GET /serebii/news` | `month` (query String)<br>`date` (query String) | `ApiKeyAuth` | `SerebiiNewsResponse` |  |
| serebii | `serebii.pokedex_pokemon` | `serebii-pokedex-pokemon` | `GET /serebii/pokedex/pokemon` | `edition` (query String enum{rby, gs, rs, dp, bw, xy, sm, swsh, sv, champions} required)<br>`pokemon` (query String required) | `ApiKeyAuth` | `SerebiiPokedexPokemonResponse` |  |
| serebii | `serebii.pokedex_pokemon_list` | `serebii-pokedex-pokemon-list` | `GET /serebii/pokedex/pokemon-list` | `edition` (query String enum{rby, gs, rs, dp, bw, xy, sm, swsh, sv, champions} required) | `ApiKeyAuth` | `SerebiiPokedexPokemonListResponse` |  |
| serebii | `serebii.pokemongo_event_detail_community_day` | `serebii-pokemongo-event-detail-community-day` | `GET /serebii/pokemongo/communityday/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailCommunityDayResponse` |  |
| serebii | `serebii.pokemongo_eggs` | `serebii-pokemongo-eggs` | `GET /serebii/pokemongo/eggs` | none | `ApiKeyAuth` | `SerebiiPokemongoEggsResponse` |  |
| serebii | `serebii.pokemongo_event_categories` | `serebii-pokemongo-event-categories` | `GET /serebii/pokemongo/event-categories` | none | `ApiKeyAuth` | `SerebiiPokemongoEventCategoriesResponse` |  |
| serebii | `serebii.pokemongo_event_only_moves` | `serebii-pokemongo-event-only-moves` | `GET /serebii/pokemongo/event-only-moves` | none | `ApiKeyAuth` | `SerebiiPokemongoEventOnlyMovesResponse` |  |
| serebii | `serebii.pokemongo_event_only_research` | `serebii-pokemongo-event-only-research` | `GET /serebii/pokemongo/event-only-research` | none | `ApiKeyAuth` | `SerebiiPokemongoEventOnlyResearchResponse` |  |
| serebii | `serebii.pokemongo_events` | `serebii-pokemongo-events` | `GET /serebii/pokemongo/events` | `category` (query String enum{events.shtml, reallifeevents.shtml, ticketevents.shtml, communityday.shtml, raidday.shtml, maxbattleday.shtml, incenseday.shtml, limitedresearchday.shtml, hatchday.shtml} required) | `ApiKeyAuth` | `SerebiiPokemongoEventsResponse` |  |
| serebii | `serebii.pokemongo_event_detail_global` | `serebii-pokemongo-event-detail-global` | `GET /serebii/pokemongo/events/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailGlobalResponse` |  |
| serebii | `serebii.pokemongo_event_detail_hatch_day` | `serebii-pokemongo-event-detail-hatch-day` | `GET /serebii/pokemongo/hatchday/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailHatchDayResponse` |  |
| serebii | `serebii.pokemongo_event_detail_incense_day` | `serebii-pokemongo-event-detail-incense-day` | `GET /serebii/pokemongo/incenseday/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailIncenseDayResponse` |  |
| serebii | `serebii.pokemongo_event_detail_research_day` | `serebii-pokemongo-event-detail-research-day` | `GET /serebii/pokemongo/limitedresearchday/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailResearchDayResponse` |  |
| serebii | `serebii.pokemongo_event_detail_max_battle_day` | `serebii-pokemongo-event-detail-max-battle-day` | `GET /serebii/pokemongo/maxbattleday/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailMaxBattleDayResponse` |  |
| serebii | `serebii.pokemongo_page` | `serebii-pokemongo-page` | `GET /serebii/pokemongo/page` | `page` (query String enum{backgrounds, buddy, evolution, exclusives, fieldresearch, gobattleleague, items, masterworkresearch, maxbattles, medals, megaevolution, moves, seasons, shadowpokemon, shiny, specialresearch, stickers, teamgorockettakeovers, tms, todaysviewresearch, weather} required) | `ApiKeyAuth` | `SerebiiPokemongoPageResponse` |  |
| serebii | `serebii.pokemongo_pokemon` | `serebii-pokemongo-pokemon` | `GET /serebii/pokemongo/pokemon` | `number` (query String required) | `ApiKeyAuth` | `SerebiiPokemongoPokemonResponse` |  |
| serebii | `serebii.pokemongo_pokemon_list` | `serebii-pokemongo-pokemon-list` | `GET /serebii/pokemongo/pokemon-list` | none | `ApiKeyAuth` | `SerebiiPokemongoPokemonListResponse` |  |
| serebii | `serebii.pokemongo_raid_bosses` | `serebii-pokemongo-raid-bosses` | `GET /serebii/pokemongo/raid-bosses` | none | `ApiKeyAuth` | `SerebiiPokemongoRaidBossesResponse` |  |
| serebii | `serebii.pokemongo_event_detail_raid_day` | `serebii-pokemongo-event-detail-raid-day` | `GET /serebii/pokemongo/raidday/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailRaidDayResponse` |  |
| serebii | `serebii.pokemongo_event_detail_real_life` | `serebii-pokemongo-event-detail-real-life` | `GET /serebii/pokemongo/reallifeevents/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailRealLifeResponse` |  |
| serebii | `serebii.pokemongo_spotlight_hours` | `serebii-pokemongo-spotlight-hours` | `GET /serebii/pokemongo/spotlight-hours` | none | `ApiKeyAuth` | `SerebiiPokemongoSpotlightHoursResponse` |  |
| serebii | `serebii.pokemongo_team_go_rocket` | `serebii-pokemongo-team-go-rocket` | `GET /serebii/pokemongo/team-go-rocket` | none | `ApiKeyAuth` | `SerebiiPokemongoTeamGoRocketResponse` |  |
| serebii | `serebii.pokemongo_event_detail_ticket` | `serebii-pokemongo-event-detail-ticket` | `GET /serebii/pokemongo/ticketevents/{filename}` | `filename` (path String required) | `ApiKeyAuth` | `SerebiiPokemongoEventDetailTicketResponse` |  |
| serebii | `serebii.pokemongo_unown_events` | `serebii-pokemongo-unown-events` | `GET /serebii/pokemongo/unown-events` | none | `ApiKeyAuth` | `SerebiiPokemongoUnownEventsResponse` |  |
| serebii | `serebii.scarletviolet_tera_raid_events` | `serebii-scarletviolet-tera-raid-events` | `GET /serebii/scarletviolet/tera-raid-events` | none | `ApiKeyAuth` | `SerebiiScarletvioletTeraRaidEventsResponse` |  |
| serebii | `serebii.serial_codes` | `serebii-serial-codes` | `GET /serebii/serial-codes` | `game` (query String enum{scarletviolet, legendsz-a, pokemonchampions, pokemonpokopia, swordshield, brilliantdiamondshiningpearl, legendsarceus, letsgopikachueevee, ultrasunultramoon, sunmoon, xy} required) | `ApiKeyAuth` | `SerebiiSerialCodesResponse` |  |
