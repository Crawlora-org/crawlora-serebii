"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class SerebiiClient(CrawloraClient):
    """Synchronous Serebii API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-serebii-python/0.1.0')
        super().__init__(*args, **kwargs)

    def abilitydex_ability(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-abilitydex-ability', params, response_type=response_type, timeout=timeout, headers=headers)

    def abilitydex_ability_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-abilitydex-ability-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def attackdex_move(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-attackdex-move', params, response_type=response_type, timeout=timeout, headers=headers)

    def attackdex_move_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-attackdex-move-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def itemdex_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-itemdex-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def itemdex_item_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-itemdex-item-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokedex_pokemon(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokedex-pokemon', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokedex_pokemon_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokedex-pokemon-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_community_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-community-day', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_eggs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-eggs', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_only_moves(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-only-moves', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_only_research(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-only-research', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_global(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-global', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_hatch_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-hatch-day', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_incense_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-incense-day', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_research_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-research-day', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_max_battle_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-max-battle-day', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-page', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_pokemon(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-pokemon', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_pokemon_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-pokemon-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_raid_bosses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-raid-bosses', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_raid_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-raid-day', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_real_life(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-real-life', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_spotlight_hours(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-spotlight-hours', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_team_go_rocket(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-team-go-rocket', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_event_detail_ticket(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-event-detail-ticket', params, response_type=response_type, timeout=timeout, headers=headers)

    def pokemongo_unown_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-pokemongo-unown-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def scarletviolet_tera_raid_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-scarletviolet-tera-raid-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def serial_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('serebii-serial-codes', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncSerebiiClient(AsyncCrawloraClient):
    """Asynchronous Serebii API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-serebii-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def abilitydex_ability(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-abilitydex-ability', params, response_type=response_type, timeout=timeout, headers=headers)

    async def abilitydex_ability_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-abilitydex-ability-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def attackdex_move(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-attackdex-move', params, response_type=response_type, timeout=timeout, headers=headers)

    async def attackdex_move_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-attackdex-move-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def itemdex_item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-itemdex-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def itemdex_item_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-itemdex-item-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokedex_pokemon(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokedex-pokemon', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokedex_pokemon_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokedex-pokemon-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_community_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-community-day', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_eggs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-eggs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_only_moves(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-only-moves', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_only_research(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-only-research', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_global(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-global', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_hatch_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-hatch-day', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_incense_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-incense-day', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_research_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-research-day', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_max_battle_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-max-battle-day', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-page', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_pokemon(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-pokemon', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_pokemon_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-pokemon-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_raid_bosses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-raid-bosses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_raid_day(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-raid-day', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_real_life(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-real-life', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_spotlight_hours(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-spotlight-hours', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_team_go_rocket(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-team-go-rocket', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_event_detail_ticket(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-event-detail-ticket', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pokemongo_unown_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-pokemongo-unown-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def scarletviolet_tera_raid_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-scarletviolet-tera-raid-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def serial_codes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('serebii-serial-codes', params, response_type=response_type, timeout=timeout, headers=headers)
