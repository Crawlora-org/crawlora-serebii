from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSerebiiSectionPageResponseDoc = TypedDict('ModelSerebiiSectionPageResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSerebiiSectionPageResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSerebiiSectionPageResponse = TypedDict('ModelSerebiiSectionPageResponse', {
    'game': NotRequired[str],
    'heading': NotRequired[str],
    'page_title': NotRequired[str],
    'resource': NotRequired[str],
    'sections': NotRequired[list[ModelSerebiiPageSection]],
    'source_url': NotRequired[str],
}, total=False)

ModelSerebiiPageSection = TypedDict('ModelSerebiiPageSection', {
    'heading': NotRequired[str],
    'images': NotRequired[list[ModelSerebiiPageImage]],
    'level': NotRequired[str],
    'lines': NotRequired[list[str]],
    'links': NotRequired[list[ModelSerebiiPageLink]],
    'tables': NotRequired[list[ModelSerebiiPageTable]],
}, total=False)

ModelSerebiiPageTable = TypedDict('ModelSerebiiPageTable', {
    'form': NotRequired[str],
    'game_tab': NotRequired[str],
    'rows': NotRequired[list[ModelSerebiiPageRow]],
    'section': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSerebiiPageRow = TypedDict('ModelSerebiiPageRow', {
    'cells': NotRequired[list[ModelSerebiiPageCell]],
}, total=False)

ModelSerebiiPageCell = TypedDict('ModelSerebiiPageCell', {
    'column_span': NotRequired[int],
    'header': NotRequired[bool],
    'images': NotRequired[list[ModelSerebiiPageImage]],
    'lines': NotRequired[list[str]],
    'links': NotRequired[list[ModelSerebiiPageLink]],
    'row_span': NotRequired[int],
    'text': NotRequired[str],
}, total=False)

ModelSerebiiPageLink = TypedDict('ModelSerebiiPageLink', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSerebiiPageImage = TypedDict('ModelSerebiiPageImage', {
    'alt': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSerebiiUnownEventsResponse = TypedDict('ModelSerebiiUnownEventsResponse', {
    'records': NotRequired[list[ModelSerebiiUnownEventRecord]],
    'source_url': NotRequired[str],
}, total=False)

ModelSerebiiUnownEventRecord = TypedDict('ModelSerebiiUnownEventRecord', {
    'available_letters': NotRequired[str],
    'date': NotRequired[str],
    'event': NotRequired[str],
    'event_links': NotRequired[list[ModelSerebiiSourceLink]],
    'locations': NotRequired[list[str]],
    'restrictions': NotRequired[str],
}, total=False)

ModelSerebiiSourceLink = TypedDict('ModelSerebiiSourceLink', {
    'column': NotRequired[str],
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSerebiiNativeEventDetailResponse = TypedDict('ModelSerebiiNativeEventDetailResponse', {
    'category': NotRequired[str],
    'filename': NotRequired[str],
    'overview': NotRequired[str],
    'page_title': NotRequired[str],
    'source_url': NotRequired[str],
    'tables': NotRequired[list[ModelSerebiiNativeDataTable]],
}, total=False)

ModelSerebiiNativeDataTable = TypedDict('ModelSerebiiNativeDataTable', {
    'column_labels': NotRequired[list[str]],
    'heading': NotRequired[str],
    'rows': NotRequired[list[ModelSerebiiNativeDataRow]],
}, total=False)

ModelSerebiiNativeDataRow = TypedDict('ModelSerebiiNativeDataRow', {
    'cells': NotRequired[list[ModelSerebiiNativeDataCell]],
}, total=False)

ModelSerebiiNativeDataCell = TypedDict('ModelSerebiiNativeDataCell', {
    'column_span': NotRequired[int],
    'links': NotRequired[list[ModelSerebiiSourceLink]],
    'row_span': NotRequired[int],
    'text': NotRequired[str],
}, total=False)

ModelSerebiiSpotlightHoursResponse = TypedDict('ModelSerebiiSpotlightHoursResponse', {
    'records': NotRequired[list[ModelSerebiiSpotlightHourRecord]],
    'source_url': NotRequired[str],
}, total=False)

ModelSerebiiSpotlightHourRecord = TypedDict('ModelSerebiiSpotlightHourRecord', {
    'date_label': NotRequired[str],
    'extra_effects': NotRequired[str],
    'pokemon_focus': NotRequired[str],
    'pokemon_links': NotRequired[list[ModelSerebiiSourceLink]],
}, total=False)

ModelSerebiiAvailabilityResponseDoc = TypedDict('ModelSerebiiAvailabilityResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSerebiiPokemonAvailabilityResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSerebiiPokemonAvailabilityResponse = TypedDict('ModelSerebiiPokemonAvailabilityResponse', {
    'duration_label': NotRequired[str],
    'page_title': NotRequired[str],
    'source_url': NotRequired[str],
    'tables': NotRequired[list[ModelSerebiiPokemonAvailabilityTable]],
}, total=False)

ModelSerebiiPokemonAvailabilityTable = TypedDict('ModelSerebiiPokemonAvailabilityTable', {
    'column_labels': NotRequired[list[str]],
    'heading': NotRequired[str],
    'rows': NotRequired[list[ModelSerebiiPokemonAvailabilityRow]],
}, total=False)

ModelSerebiiPokemonAvailabilityRow = TypedDict('ModelSerebiiPokemonAvailabilityRow', {
    'capture_values': NotRequired[list[ModelSerebiiPokemonCaptureValue]],
    'egg_distance': NotRequired[str],
    'hatch_cp': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'pokemon_url': NotRequired[str],
    'raid_cp': NotRequired[str],
    'section_heading': NotRequired[str],
    'shiny_label': NotRequired[str],
    'types': NotRequired[list[ModelSerebiiPokemonTypeLink]],
}, total=False)

ModelSerebiiPokemonTypeLink = TypedDict('ModelSerebiiPokemonTypeLink', {
    'icon_url': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelSerebiiPokemonCaptureValue = TypedDict('ModelSerebiiPokemonCaptureValue', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelSerebiiIndexResponseDoc = TypedDict('ModelSerebiiIndexResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSerebiiReferenceIndexResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSerebiiReferenceIndexResponse = TypedDict('ModelSerebiiReferenceIndexResponse', {
    'edition': NotRequired[str],
    'groups': NotRequired[list[ModelSerebiiIndexGroup]],
    'ids': NotRequired[list[str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelSerebiiIndexGroup = TypedDict('ModelSerebiiIndexGroup', {
    'entries': NotRequired[list[ModelSerebiiIndexEntry]],
    'label': NotRequired[str],
}, total=False)

ModelSerebiiIndexEntry = TypedDict('ModelSerebiiIndexEntry', {
    'id': NotRequired[str],
    'label': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSerebiiReferencePageResponseDoc = TypedDict('ModelSerebiiReferencePageResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSerebiiReferencePageResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSerebiiReferencePageResponse = TypedDict('ModelSerebiiReferencePageResponse', {
    'edition': NotRequired[str],
    'heading': NotRequired[str],
    'id': NotRequired[str],
    'page_title': NotRequired[str],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
    'tables': NotRequired[list[ModelSerebiiPageTable]],
}, total=False)

ModelSerebiiEventsResponse = TypedDict('ModelSerebiiEventsResponse', {
    'category': NotRequired[ModelSerebiiEventCategory],
    'records': NotRequired[list[ModelSerebiiEventRecord]],
    'source_url': NotRequired[str],
}, total=False)

ModelSerebiiEventRecord = TypedDict('ModelSerebiiEventRecord', {
    'dates': NotRequired[str],
    'duration': NotRequired[str],
    'focus': NotRequired[str],
    'location': NotRequired[str],
    'name': NotRequired[str],
    'picture_url': NotRequired[str],
    'source_links': NotRequired[list[ModelSerebiiSourceLink]],
    'special_move': NotRequired[str],
}, total=False)

ModelSerebiiEventCategory = TypedDict('ModelSerebiiEventCategory', {
    'category': NotRequired[str],
    'name': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelSerebiiEventOnlyResearchResponse = TypedDict('ModelSerebiiEventOnlyResearchResponse', {
    'page_title': NotRequired[str],
    'source_url': NotRequired[str],
    'table': NotRequired[ModelSerebiiNativeDataTable],
}, total=False)

ModelSerebiiEventOnlyMovesResponse = TypedDict('ModelSerebiiEventOnlyMovesResponse', {
    'page_title': NotRequired[str],
    'source_url': NotRequired[str],
    'tables': NotRequired[list[ModelSerebiiNativeDataTable]],
}, total=False)

ModelSerebiiEventCategoriesResponse = TypedDict('ModelSerebiiEventCategoriesResponse', {
    'categories': NotRequired[list[ModelSerebiiEventCategory]],
}, total=False)

ModelSerebiiNewsResponseDoc = TypedDict('ModelSerebiiNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSerebiiNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSerebiiNewsResponse = TypedDict('ModelSerebiiNewsResponse', {
    'date': NotRequired[str],
    'month': NotRequired[str],
    'page_title': NotRequired[str],
    'posts': NotRequired[list[ModelSerebiiNewsPost]],
    'source_url': NotRequired[str],
}, total=False)

ModelSerebiiNewsPost = TypedDict('ModelSerebiiNewsPost', {
    'author': NotRequired[str],
    'author_url': NotRequired[str],
    'date_label': NotRequired[str],
    'intro': NotRequired[list[str]],
    'items': NotRequired[list[ModelSerebiiNewsItem]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSerebiiNewsItem = TypedDict('ModelSerebiiNewsItem', {
    'department': NotRequired[str],
    'images': NotRequired[list[ModelSerebiiPageImage]],
    'lines': NotRequired[list[str]],
    'links': NotRequired[list[ModelSerebiiPageLink]],
    'title': NotRequired[str],
}, total=False)

SerebiiAbilitydexAbilityResponse = ModelSerebiiReferencePageResponseDoc
SerebiiAbilitydexAbilityParams = TypedDict('SerebiiAbilitydexAbilityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ability': Required[str],
}, total=False)

SerebiiAbilitydexAbilityListResponse = ModelSerebiiIndexResponseDoc
SerebiiAbilitydexAbilityListParams = TypedDict('SerebiiAbilitydexAbilityListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiAttackdexMoveResponse = ModelSerebiiReferencePageResponseDoc
SerebiiAttackdexMoveParams = TypedDict('SerebiiAttackdexMoveParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
    'move': Required[str],
}, total=False)

SerebiiAttackdexMoveListResponse = ModelSerebiiIndexResponseDoc
SerebiiAttackdexMoveListParams = TypedDict('SerebiiAttackdexMoveListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
}, total=False)

SerebiiItemdexItemResponse = ModelSerebiiReferencePageResponseDoc
SerebiiItemdexItemParams = TypedDict('SerebiiItemdexItemParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item': Required[str],
}, total=False)

SerebiiItemdexItemListResponse = ModelSerebiiIndexResponseDoc
SerebiiItemdexItemListParams = TypedDict('SerebiiItemdexItemListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiNewsResponse = ModelSerebiiNewsResponseDoc
SerebiiNewsParams = TypedDict('SerebiiNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'month': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

SerebiiPokedexPokemonResponse = ModelSerebiiReferencePageResponseDoc
SerebiiPokedexPokemonParams = TypedDict('SerebiiPokedexPokemonParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
    'pokemon': Required[str],
}, total=False)

SerebiiPokedexPokemonListResponse = ModelSerebiiIndexResponseDoc
SerebiiPokedexPokemonListParams = TypedDict('SerebiiPokedexPokemonListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
}, total=False)

SerebiiPokemongoEventDetailCommunityDayResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailCommunityDayParams = TypedDict('SerebiiPokemongoEventDetailCommunityDayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEggsResponse = ModelSerebiiAvailabilityResponseDoc
SerebiiPokemongoEggsParams = TypedDict('SerebiiPokemongoEggsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiPokemongoEventCategoriesResponse = ModelSerebiiEventCategoriesResponse
SerebiiPokemongoEventCategoriesParams = TypedDict('SerebiiPokemongoEventCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiPokemongoEventOnlyMovesResponse = ModelSerebiiEventOnlyMovesResponse
SerebiiPokemongoEventOnlyMovesParams = TypedDict('SerebiiPokemongoEventOnlyMovesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiPokemongoEventOnlyResearchResponse = ModelSerebiiEventOnlyResearchResponse
SerebiiPokemongoEventOnlyResearchParams = TypedDict('SerebiiPokemongoEventOnlyResearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiPokemongoEventsResponse = ModelSerebiiEventsResponse
SerebiiPokemongoEventsParams = TypedDict('SerebiiPokemongoEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[Literal['events.shtml', 'reallifeevents.shtml', 'ticketevents.shtml', 'communityday.shtml', 'raidday.shtml', 'maxbattleday.shtml', 'incenseday.shtml', 'limitedresearchday.shtml', 'hatchday.shtml']],
}, total=False)

SerebiiPokemongoEventDetailGlobalResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailGlobalParams = TypedDict('SerebiiPokemongoEventDetailGlobalParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailHatchDayResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailHatchDayParams = TypedDict('SerebiiPokemongoEventDetailHatchDayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailIncenseDayResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailIncenseDayParams = TypedDict('SerebiiPokemongoEventDetailIncenseDayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailResearchDayResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailResearchDayParams = TypedDict('SerebiiPokemongoEventDetailResearchDayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailMaxBattleDayResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailMaxBattleDayParams = TypedDict('SerebiiPokemongoEventDetailMaxBattleDayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoPageResponse = ModelSerebiiReferencePageResponseDoc
SerebiiPokemongoPageParams = TypedDict('SerebiiPokemongoPageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': Required[Literal['backgrounds', 'buddy', 'evolution', 'exclusives', 'fieldresearch', 'gobattleleague', 'items', 'masterworkresearch', 'maxbattles', 'medals', 'megaevolution', 'moves', 'seasons', 'shadowpokemon', 'shiny', 'specialresearch', 'stickers', 'teamgorockettakeovers', 'tms', 'todaysviewresearch', 'weather']],
}, total=False)

SerebiiPokemongoPokemonResponse = ModelSerebiiReferencePageResponseDoc
SerebiiPokemongoPokemonParams = TypedDict('SerebiiPokemongoPokemonParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'number': Required[str],
}, total=False)

SerebiiPokemongoPokemonListResponse = ModelSerebiiIndexResponseDoc
SerebiiPokemongoPokemonListParams = TypedDict('SerebiiPokemongoPokemonListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiPokemongoRaidBossesResponse = ModelSerebiiAvailabilityResponseDoc
SerebiiPokemongoRaidBossesParams = TypedDict('SerebiiPokemongoRaidBossesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiPokemongoEventDetailRaidDayResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailRaidDayParams = TypedDict('SerebiiPokemongoEventDetailRaidDayParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailRealLifeResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailRealLifeParams = TypedDict('SerebiiPokemongoEventDetailRealLifeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoSpotlightHoursResponse = ModelSerebiiSpotlightHoursResponse
SerebiiPokemongoSpotlightHoursParams = TypedDict('SerebiiPokemongoSpotlightHoursParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiPokemongoTeamGoRocketResponse = ModelSerebiiSectionPageResponseDoc
SerebiiPokemongoTeamGoRocketParams = TypedDict('SerebiiPokemongoTeamGoRocketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiPokemongoEventDetailTicketResponse = ModelSerebiiNativeEventDetailResponse
SerebiiPokemongoEventDetailTicketParams = TypedDict('SerebiiPokemongoEventDetailTicketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoUnownEventsResponse = ModelSerebiiUnownEventsResponse
SerebiiPokemongoUnownEventsParams = TypedDict('SerebiiPokemongoUnownEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiScarletvioletTeraRaidEventsResponse = ModelSerebiiSectionPageResponseDoc
SerebiiScarletvioletTeraRaidEventsParams = TypedDict('SerebiiScarletvioletTeraRaidEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SerebiiSerialCodesResponse = ModelSerebiiSectionPageResponseDoc
SerebiiSerialCodesParams = TypedDict('SerebiiSerialCodesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game': Required[Literal['scarletviolet', 'legendsz-a', 'pokemonchampions', 'pokemonpokopia', 'swordshield', 'brilliantdiamondshiningpearl', 'legendsarceus', 'letsgopikachueevee', 'ultrasunultramoon', 'sunmoon', 'xy']],
}, total=False)

class SerebiiGroup:
    @overload
    def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityStreamParams]) -> BinaryIO: ...
    @overload
    def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityTextResponseParams]) -> str: ...
    @overload
    def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityDefaultParams]) -> SerebiiAbilitydexAbilityResponse: ...
    @overload
    def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListStreamParams]) -> BinaryIO: ...
    @overload
    def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListTextResponseParams]) -> str: ...
    @overload
    def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListDefaultParams]) -> SerebiiAbilitydexAbilityListResponse: ...
    @overload
    def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveStreamParams]) -> BinaryIO: ...
    @overload
    def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveTextResponseParams]) -> str: ...
    @overload
    def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveDefaultParams]) -> SerebiiAttackdexMoveResponse: ...
    @overload
    def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListStreamParams]) -> BinaryIO: ...
    @overload
    def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListTextResponseParams]) -> str: ...
    @overload
    def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListDefaultParams]) -> SerebiiAttackdexMoveListResponse: ...
    @overload
    def itemdex_item(self, **params: Unpack[SerebiiItemdexItemStreamParams]) -> BinaryIO: ...
    @overload
    def itemdex_item(self, **params: Unpack[SerebiiItemdexItemTextResponseParams]) -> str: ...
    @overload
    def itemdex_item(self, **params: Unpack[SerebiiItemdexItemDefaultParams]) -> SerebiiItemdexItemResponse: ...
    @overload
    def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListStreamParams]) -> BinaryIO: ...
    @overload
    def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListTextResponseParams]) -> str: ...
    @overload
    def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListDefaultParams]) -> SerebiiItemdexItemListResponse: ...
    @overload
    def news(self, **params: Unpack[SerebiiNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[SerebiiNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[SerebiiNewsDefaultParams]) -> SerebiiNewsResponse: ...
    @overload
    def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonStreamParams]) -> BinaryIO: ...
    @overload
    def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonTextResponseParams]) -> str: ...
    @overload
    def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonDefaultParams]) -> SerebiiPokedexPokemonResponse: ...
    @overload
    def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListStreamParams]) -> BinaryIO: ...
    @overload
    def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListTextResponseParams]) -> str: ...
    @overload
    def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListDefaultParams]) -> SerebiiPokedexPokemonListResponse: ...
    @overload
    def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayDefaultParams]) -> SerebiiPokemongoEventDetailCommunityDayResponse: ...
    @overload
    def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsTextResponseParams]) -> str: ...
    @overload
    def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsDefaultParams]) -> SerebiiPokemongoEggsResponse: ...
    @overload
    def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesDefaultParams]) -> SerebiiPokemongoEventCategoriesResponse: ...
    @overload
    def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesDefaultParams]) -> SerebiiPokemongoEventOnlyMovesResponse: ...
    @overload
    def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchDefaultParams]) -> SerebiiPokemongoEventOnlyResearchResponse: ...
    @overload
    def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsTextResponseParams]) -> str: ...
    @overload
    def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsDefaultParams]) -> SerebiiPokemongoEventsResponse: ...
    @overload
    def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalDefaultParams]) -> SerebiiPokemongoEventDetailGlobalResponse: ...
    @overload
    def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayDefaultParams]) -> SerebiiPokemongoEventDetailHatchDayResponse: ...
    @overload
    def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayDefaultParams]) -> SerebiiPokemongoEventDetailIncenseDayResponse: ...
    @overload
    def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayDefaultParams]) -> SerebiiPokemongoEventDetailResearchDayResponse: ...
    @overload
    def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayDefaultParams]) -> SerebiiPokemongoEventDetailMaxBattleDayResponse: ...
    @overload
    def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageTextResponseParams]) -> str: ...
    @overload
    def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageDefaultParams]) -> SerebiiPokemongoPageResponse: ...
    @overload
    def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonTextResponseParams]) -> str: ...
    @overload
    def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonDefaultParams]) -> SerebiiPokemongoPokemonResponse: ...
    @overload
    def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListTextResponseParams]) -> str: ...
    @overload
    def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListDefaultParams]) -> SerebiiPokemongoPokemonListResponse: ...
    @overload
    def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesTextResponseParams]) -> str: ...
    @overload
    def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesDefaultParams]) -> SerebiiPokemongoRaidBossesResponse: ...
    @overload
    def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayDefaultParams]) -> SerebiiPokemongoEventDetailRaidDayResponse: ...
    @overload
    def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeDefaultParams]) -> SerebiiPokemongoEventDetailRealLifeResponse: ...
    @overload
    def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursTextResponseParams]) -> str: ...
    @overload
    def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursDefaultParams]) -> SerebiiPokemongoSpotlightHoursResponse: ...
    @overload
    def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketTextResponseParams]) -> str: ...
    @overload
    def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketDefaultParams]) -> SerebiiPokemongoTeamGoRocketResponse: ...
    @overload
    def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketDefaultParams]) -> SerebiiPokemongoEventDetailTicketResponse: ...
    @overload
    def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsTextResponseParams]) -> str: ...
    @overload
    def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsDefaultParams]) -> SerebiiPokemongoUnownEventsResponse: ...
    @overload
    def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsStreamParams]) -> BinaryIO: ...
    @overload
    def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsTextResponseParams]) -> str: ...
    @overload
    def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsDefaultParams]) -> SerebiiScarletvioletTeraRaidEventsResponse: ...
    @overload
    def serial_codes(self, **params: Unpack[SerebiiSerialCodesStreamParams]) -> BinaryIO: ...
    @overload
    def serial_codes(self, **params: Unpack[SerebiiSerialCodesTextResponseParams]) -> str: ...
    @overload
    def serial_codes(self, **params: Unpack[SerebiiSerialCodesDefaultParams]) -> SerebiiSerialCodesResponse: ...

OperationId = Literal[
    'serebii-abilitydex-ability',
    'serebii-abilitydex-ability-list',
    'serebii-attackdex-move',
    'serebii-attackdex-move-list',
    'serebii-itemdex-item',
    'serebii-itemdex-item-list',
    'serebii-news',
    'serebii-pokedex-pokemon',
    'serebii-pokedex-pokemon-list',
    'serebii-pokemongo-event-detail-community-day',
    'serebii-pokemongo-eggs',
    'serebii-pokemongo-event-categories',
    'serebii-pokemongo-event-only-moves',
    'serebii-pokemongo-event-only-research',
    'serebii-pokemongo-events',
    'serebii-pokemongo-event-detail-global',
    'serebii-pokemongo-event-detail-hatch-day',
    'serebii-pokemongo-event-detail-incense-day',
    'serebii-pokemongo-event-detail-research-day',
    'serebii-pokemongo-event-detail-max-battle-day',
    'serebii-pokemongo-page',
    'serebii-pokemongo-pokemon',
    'serebii-pokemongo-pokemon-list',
    'serebii-pokemongo-raid-bosses',
    'serebii-pokemongo-event-detail-raid-day',
    'serebii-pokemongo-event-detail-real-life',
    'serebii-pokemongo-spotlight-hours',
    'serebii-pokemongo-team-go-rocket',
    'serebii-pokemongo-event-detail-ticket',
    'serebii-pokemongo-unown-events',
    'serebii-scarletviolet-tera-raid-events',
    'serebii-serial-codes',
]

class CrawloraClient:
    serebii: SerebiiGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-abilitydex-ability'],
        params: SerebiiAbilitydexAbilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiAbilitydexAbilityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-abilitydex-ability-list'],
        params: SerebiiAbilitydexAbilityListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiAbilitydexAbilityListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-attackdex-move'],
        params: SerebiiAttackdexMoveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiAttackdexMoveResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-attackdex-move-list'],
        params: SerebiiAttackdexMoveListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiAttackdexMoveListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-itemdex-item'],
        params: SerebiiItemdexItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiItemdexItemResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-itemdex-item-list'],
        params: SerebiiItemdexItemListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiItemdexItemListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-news'],
        params: SerebiiNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokedex-pokemon'],
        params: SerebiiPokedexPokemonParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokedexPokemonResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokedex-pokemon-list'],
        params: SerebiiPokedexPokemonListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokedexPokemonListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-community-day'],
        params: SerebiiPokemongoEventDetailCommunityDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailCommunityDayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-eggs'],
        params: SerebiiPokemongoEggsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEggsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-categories'],
        params: SerebiiPokemongoEventCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-only-moves'],
        params: SerebiiPokemongoEventOnlyMovesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventOnlyMovesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-only-research'],
        params: SerebiiPokemongoEventOnlyResearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventOnlyResearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-events'],
        params: SerebiiPokemongoEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-global'],
        params: SerebiiPokemongoEventDetailGlobalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailGlobalResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-hatch-day'],
        params: SerebiiPokemongoEventDetailHatchDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailHatchDayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-incense-day'],
        params: SerebiiPokemongoEventDetailIncenseDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailIncenseDayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-research-day'],
        params: SerebiiPokemongoEventDetailResearchDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailResearchDayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-max-battle-day'],
        params: SerebiiPokemongoEventDetailMaxBattleDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailMaxBattleDayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-page'],
        params: SerebiiPokemongoPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoPageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-pokemon'],
        params: SerebiiPokemongoPokemonParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoPokemonResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-pokemon-list'],
        params: SerebiiPokemongoPokemonListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoPokemonListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-raid-bosses'],
        params: SerebiiPokemongoRaidBossesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoRaidBossesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-raid-day'],
        params: SerebiiPokemongoEventDetailRaidDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailRaidDayResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-real-life'],
        params: SerebiiPokemongoEventDetailRealLifeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailRealLifeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-spotlight-hours'],
        params: SerebiiPokemongoSpotlightHoursParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoSpotlightHoursResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-team-go-rocket'],
        params: SerebiiPokemongoTeamGoRocketParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoTeamGoRocketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-ticket'],
        params: SerebiiPokemongoEventDetailTicketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailTicketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-pokemongo-unown-events'],
        params: SerebiiPokemongoUnownEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoUnownEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-scarletviolet-tera-raid-events'],
        params: SerebiiScarletvioletTeraRaidEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiScarletvioletTeraRaidEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['serebii-serial-codes'],
        params: SerebiiSerialCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiSerialCodesResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-abilitydex-ability'],
        params: SerebiiAbilitydexAbilityParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiAbilitydexAbilityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-abilitydex-ability-list'],
        params: SerebiiAbilitydexAbilityListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiAbilitydexAbilityListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-attackdex-move'],
        params: SerebiiAttackdexMoveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiAttackdexMoveResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-attackdex-move-list'],
        params: SerebiiAttackdexMoveListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiAttackdexMoveListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-itemdex-item'],
        params: SerebiiItemdexItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiItemdexItemResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-itemdex-item-list'],
        params: SerebiiItemdexItemListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiItemdexItemListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-news'],
        params: SerebiiNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokedex-pokemon'],
        params: SerebiiPokedexPokemonParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokedexPokemonResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokedex-pokemon-list'],
        params: SerebiiPokedexPokemonListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokedexPokemonListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-community-day'],
        params: SerebiiPokemongoEventDetailCommunityDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailCommunityDayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-eggs'],
        params: SerebiiPokemongoEggsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEggsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-categories'],
        params: SerebiiPokemongoEventCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-only-moves'],
        params: SerebiiPokemongoEventOnlyMovesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventOnlyMovesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-only-research'],
        params: SerebiiPokemongoEventOnlyResearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventOnlyResearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-events'],
        params: SerebiiPokemongoEventsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-global'],
        params: SerebiiPokemongoEventDetailGlobalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailGlobalResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-hatch-day'],
        params: SerebiiPokemongoEventDetailHatchDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailHatchDayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-incense-day'],
        params: SerebiiPokemongoEventDetailIncenseDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailIncenseDayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-research-day'],
        params: SerebiiPokemongoEventDetailResearchDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailResearchDayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-max-battle-day'],
        params: SerebiiPokemongoEventDetailMaxBattleDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailMaxBattleDayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-page'],
        params: SerebiiPokemongoPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoPageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-pokemon'],
        params: SerebiiPokemongoPokemonParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoPokemonResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-pokemon-list'],
        params: SerebiiPokemongoPokemonListParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoPokemonListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-raid-bosses'],
        params: SerebiiPokemongoRaidBossesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoRaidBossesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-raid-day'],
        params: SerebiiPokemongoEventDetailRaidDayParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailRaidDayResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-real-life'],
        params: SerebiiPokemongoEventDetailRealLifeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailRealLifeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-spotlight-hours'],
        params: SerebiiPokemongoSpotlightHoursParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoSpotlightHoursResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-team-go-rocket'],
        params: SerebiiPokemongoTeamGoRocketParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoTeamGoRocketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-event-detail-ticket'],
        params: SerebiiPokemongoEventDetailTicketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoEventDetailTicketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-pokemongo-unown-events'],
        params: SerebiiPokemongoUnownEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiPokemongoUnownEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-scarletviolet-tera-raid-events'],
        params: SerebiiScarletvioletTeraRaidEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiScarletvioletTeraRaidEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['serebii-serial-codes'],
        params: SerebiiSerialCodesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SerebiiSerialCodesResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SerebiiClient(CrawloraClient):
    def __enter__(self) -> SerebiiClient: ...
    @overload
    def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityStreamParams]) -> BinaryIO: ...
    @overload
    def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityTextResponseParams]) -> str: ...
    @overload
    def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityDefaultParams]) -> SerebiiAbilitydexAbilityResponse: ...
    @overload
    def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListStreamParams]) -> BinaryIO: ...
    @overload
    def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListTextResponseParams]) -> str: ...
    @overload
    def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListDefaultParams]) -> SerebiiAbilitydexAbilityListResponse: ...
    @overload
    def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveStreamParams]) -> BinaryIO: ...
    @overload
    def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveTextResponseParams]) -> str: ...
    @overload
    def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveDefaultParams]) -> SerebiiAttackdexMoveResponse: ...
    @overload
    def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListStreamParams]) -> BinaryIO: ...
    @overload
    def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListTextResponseParams]) -> str: ...
    @overload
    def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListDefaultParams]) -> SerebiiAttackdexMoveListResponse: ...
    @overload
    def itemdex_item(self, **params: Unpack[SerebiiItemdexItemStreamParams]) -> BinaryIO: ...
    @overload
    def itemdex_item(self, **params: Unpack[SerebiiItemdexItemTextResponseParams]) -> str: ...
    @overload
    def itemdex_item(self, **params: Unpack[SerebiiItemdexItemDefaultParams]) -> SerebiiItemdexItemResponse: ...
    @overload
    def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListStreamParams]) -> BinaryIO: ...
    @overload
    def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListTextResponseParams]) -> str: ...
    @overload
    def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListDefaultParams]) -> SerebiiItemdexItemListResponse: ...
    @overload
    def news(self, **params: Unpack[SerebiiNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[SerebiiNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[SerebiiNewsDefaultParams]) -> SerebiiNewsResponse: ...
    @overload
    def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonStreamParams]) -> BinaryIO: ...
    @overload
    def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonTextResponseParams]) -> str: ...
    @overload
    def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonDefaultParams]) -> SerebiiPokedexPokemonResponse: ...
    @overload
    def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListStreamParams]) -> BinaryIO: ...
    @overload
    def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListTextResponseParams]) -> str: ...
    @overload
    def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListDefaultParams]) -> SerebiiPokedexPokemonListResponse: ...
    @overload
    def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayDefaultParams]) -> SerebiiPokemongoEventDetailCommunityDayResponse: ...
    @overload
    def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsTextResponseParams]) -> str: ...
    @overload
    def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsDefaultParams]) -> SerebiiPokemongoEggsResponse: ...
    @overload
    def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesDefaultParams]) -> SerebiiPokemongoEventCategoriesResponse: ...
    @overload
    def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesDefaultParams]) -> SerebiiPokemongoEventOnlyMovesResponse: ...
    @overload
    def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchDefaultParams]) -> SerebiiPokemongoEventOnlyResearchResponse: ...
    @overload
    def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsTextResponseParams]) -> str: ...
    @overload
    def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsDefaultParams]) -> SerebiiPokemongoEventsResponse: ...
    @overload
    def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalDefaultParams]) -> SerebiiPokemongoEventDetailGlobalResponse: ...
    @overload
    def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayDefaultParams]) -> SerebiiPokemongoEventDetailHatchDayResponse: ...
    @overload
    def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayDefaultParams]) -> SerebiiPokemongoEventDetailIncenseDayResponse: ...
    @overload
    def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayDefaultParams]) -> SerebiiPokemongoEventDetailResearchDayResponse: ...
    @overload
    def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayDefaultParams]) -> SerebiiPokemongoEventDetailMaxBattleDayResponse: ...
    @overload
    def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageTextResponseParams]) -> str: ...
    @overload
    def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageDefaultParams]) -> SerebiiPokemongoPageResponse: ...
    @overload
    def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonTextResponseParams]) -> str: ...
    @overload
    def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonDefaultParams]) -> SerebiiPokemongoPokemonResponse: ...
    @overload
    def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListTextResponseParams]) -> str: ...
    @overload
    def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListDefaultParams]) -> SerebiiPokemongoPokemonListResponse: ...
    @overload
    def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesTextResponseParams]) -> str: ...
    @overload
    def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesDefaultParams]) -> SerebiiPokemongoRaidBossesResponse: ...
    @overload
    def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayDefaultParams]) -> SerebiiPokemongoEventDetailRaidDayResponse: ...
    @overload
    def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeDefaultParams]) -> SerebiiPokemongoEventDetailRealLifeResponse: ...
    @overload
    def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursTextResponseParams]) -> str: ...
    @overload
    def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursDefaultParams]) -> SerebiiPokemongoSpotlightHoursResponse: ...
    @overload
    def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketTextResponseParams]) -> str: ...
    @overload
    def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketDefaultParams]) -> SerebiiPokemongoTeamGoRocketResponse: ...
    @overload
    def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketTextResponseParams]) -> str: ...
    @overload
    def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketDefaultParams]) -> SerebiiPokemongoEventDetailTicketResponse: ...
    @overload
    def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsStreamParams]) -> BinaryIO: ...
    @overload
    def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsTextResponseParams]) -> str: ...
    @overload
    def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsDefaultParams]) -> SerebiiPokemongoUnownEventsResponse: ...
    @overload
    def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsStreamParams]) -> BinaryIO: ...
    @overload
    def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsTextResponseParams]) -> str: ...
    @overload
    def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsDefaultParams]) -> SerebiiScarletvioletTeraRaidEventsResponse: ...
    @overload
    def serial_codes(self, **params: Unpack[SerebiiSerialCodesStreamParams]) -> BinaryIO: ...
    @overload
    def serial_codes(self, **params: Unpack[SerebiiSerialCodesTextResponseParams]) -> str: ...
    @overload
    def serial_codes(self, **params: Unpack[SerebiiSerialCodesDefaultParams]) -> SerebiiSerialCodesResponse: ...

class AsyncSerebiiClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSerebiiClient: ...
    serebii: _AsyncSerebiiGroup
    @overload
    async def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityStreamParams]) -> BinaryIO: ...
    @overload
    async def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityTextResponseParams]) -> str: ...
    @overload
    async def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityDefaultParams]) -> SerebiiAbilitydexAbilityResponse: ...
    @overload
    async def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListStreamParams]) -> BinaryIO: ...
    @overload
    async def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListTextResponseParams]) -> str: ...
    @overload
    async def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListDefaultParams]) -> SerebiiAbilitydexAbilityListResponse: ...
    @overload
    async def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveStreamParams]) -> BinaryIO: ...
    @overload
    async def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveTextResponseParams]) -> str: ...
    @overload
    async def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveDefaultParams]) -> SerebiiAttackdexMoveResponse: ...
    @overload
    async def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListStreamParams]) -> BinaryIO: ...
    @overload
    async def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListTextResponseParams]) -> str: ...
    @overload
    async def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListDefaultParams]) -> SerebiiAttackdexMoveListResponse: ...
    @overload
    async def itemdex_item(self, **params: Unpack[SerebiiItemdexItemStreamParams]) -> BinaryIO: ...
    @overload
    async def itemdex_item(self, **params: Unpack[SerebiiItemdexItemTextResponseParams]) -> str: ...
    @overload
    async def itemdex_item(self, **params: Unpack[SerebiiItemdexItemDefaultParams]) -> SerebiiItemdexItemResponse: ...
    @overload
    async def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListStreamParams]) -> BinaryIO: ...
    @overload
    async def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListTextResponseParams]) -> str: ...
    @overload
    async def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListDefaultParams]) -> SerebiiItemdexItemListResponse: ...
    @overload
    async def news(self, **params: Unpack[SerebiiNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[SerebiiNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[SerebiiNewsDefaultParams]) -> SerebiiNewsResponse: ...
    @overload
    async def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonStreamParams]) -> BinaryIO: ...
    @overload
    async def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonTextResponseParams]) -> str: ...
    @overload
    async def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonDefaultParams]) -> SerebiiPokedexPokemonResponse: ...
    @overload
    async def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListStreamParams]) -> BinaryIO: ...
    @overload
    async def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListTextResponseParams]) -> str: ...
    @overload
    async def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListDefaultParams]) -> SerebiiPokedexPokemonListResponse: ...
    @overload
    async def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayDefaultParams]) -> SerebiiPokemongoEventDetailCommunityDayResponse: ...
    @overload
    async def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsDefaultParams]) -> SerebiiPokemongoEggsResponse: ...
    @overload
    async def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesDefaultParams]) -> SerebiiPokemongoEventCategoriesResponse: ...
    @overload
    async def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesDefaultParams]) -> SerebiiPokemongoEventOnlyMovesResponse: ...
    @overload
    async def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchDefaultParams]) -> SerebiiPokemongoEventOnlyResearchResponse: ...
    @overload
    async def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsDefaultParams]) -> SerebiiPokemongoEventsResponse: ...
    @overload
    async def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalDefaultParams]) -> SerebiiPokemongoEventDetailGlobalResponse: ...
    @overload
    async def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayDefaultParams]) -> SerebiiPokemongoEventDetailHatchDayResponse: ...
    @overload
    async def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayDefaultParams]) -> SerebiiPokemongoEventDetailIncenseDayResponse: ...
    @overload
    async def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayDefaultParams]) -> SerebiiPokemongoEventDetailResearchDayResponse: ...
    @overload
    async def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayDefaultParams]) -> SerebiiPokemongoEventDetailMaxBattleDayResponse: ...
    @overload
    async def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageDefaultParams]) -> SerebiiPokemongoPageResponse: ...
    @overload
    async def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonDefaultParams]) -> SerebiiPokemongoPokemonResponse: ...
    @overload
    async def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListDefaultParams]) -> SerebiiPokemongoPokemonListResponse: ...
    @overload
    async def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesDefaultParams]) -> SerebiiPokemongoRaidBossesResponse: ...
    @overload
    async def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayDefaultParams]) -> SerebiiPokemongoEventDetailRaidDayResponse: ...
    @overload
    async def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeDefaultParams]) -> SerebiiPokemongoEventDetailRealLifeResponse: ...
    @overload
    async def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursDefaultParams]) -> SerebiiPokemongoSpotlightHoursResponse: ...
    @overload
    async def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketDefaultParams]) -> SerebiiPokemongoTeamGoRocketResponse: ...
    @overload
    async def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketDefaultParams]) -> SerebiiPokemongoEventDetailTicketResponse: ...
    @overload
    async def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsDefaultParams]) -> SerebiiPokemongoUnownEventsResponse: ...
    @overload
    async def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsTextResponseParams]) -> str: ...
    @overload
    async def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsDefaultParams]) -> SerebiiScarletvioletTeraRaidEventsResponse: ...
    @overload
    async def serial_codes(self, **params: Unpack[SerebiiSerialCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def serial_codes(self, **params: Unpack[SerebiiSerialCodesTextResponseParams]) -> str: ...
    @overload
    async def serial_codes(self, **params: Unpack[SerebiiSerialCodesDefaultParams]) -> SerebiiSerialCodesResponse: ...

class _AsyncSerebiiGroup:
    @overload
    async def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityStreamParams]) -> BinaryIO: ...
    @overload
    async def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityTextResponseParams]) -> str: ...
    @overload
    async def abilitydex_ability(self, **params: Unpack[SerebiiAbilitydexAbilityDefaultParams]) -> SerebiiAbilitydexAbilityResponse: ...
    @overload
    async def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListStreamParams]) -> BinaryIO: ...
    @overload
    async def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListTextResponseParams]) -> str: ...
    @overload
    async def abilitydex_ability_list(self, **params: Unpack[SerebiiAbilitydexAbilityListDefaultParams]) -> SerebiiAbilitydexAbilityListResponse: ...
    @overload
    async def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveStreamParams]) -> BinaryIO: ...
    @overload
    async def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveTextResponseParams]) -> str: ...
    @overload
    async def attackdex_move(self, **params: Unpack[SerebiiAttackdexMoveDefaultParams]) -> SerebiiAttackdexMoveResponse: ...
    @overload
    async def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListStreamParams]) -> BinaryIO: ...
    @overload
    async def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListTextResponseParams]) -> str: ...
    @overload
    async def attackdex_move_list(self, **params: Unpack[SerebiiAttackdexMoveListDefaultParams]) -> SerebiiAttackdexMoveListResponse: ...
    @overload
    async def itemdex_item(self, **params: Unpack[SerebiiItemdexItemStreamParams]) -> BinaryIO: ...
    @overload
    async def itemdex_item(self, **params: Unpack[SerebiiItemdexItemTextResponseParams]) -> str: ...
    @overload
    async def itemdex_item(self, **params: Unpack[SerebiiItemdexItemDefaultParams]) -> SerebiiItemdexItemResponse: ...
    @overload
    async def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListStreamParams]) -> BinaryIO: ...
    @overload
    async def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListTextResponseParams]) -> str: ...
    @overload
    async def itemdex_item_list(self, **params: Unpack[SerebiiItemdexItemListDefaultParams]) -> SerebiiItemdexItemListResponse: ...
    @overload
    async def news(self, **params: Unpack[SerebiiNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[SerebiiNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[SerebiiNewsDefaultParams]) -> SerebiiNewsResponse: ...
    @overload
    async def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonStreamParams]) -> BinaryIO: ...
    @overload
    async def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonTextResponseParams]) -> str: ...
    @overload
    async def pokedex_pokemon(self, **params: Unpack[SerebiiPokedexPokemonDefaultParams]) -> SerebiiPokedexPokemonResponse: ...
    @overload
    async def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListStreamParams]) -> BinaryIO: ...
    @overload
    async def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListTextResponseParams]) -> str: ...
    @overload
    async def pokedex_pokemon_list(self, **params: Unpack[SerebiiPokedexPokemonListDefaultParams]) -> SerebiiPokedexPokemonListResponse: ...
    @overload
    async def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_community_day(self, **params: Unpack[SerebiiPokemongoEventDetailCommunityDayDefaultParams]) -> SerebiiPokemongoEventDetailCommunityDayResponse: ...
    @overload
    async def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_eggs(self, **params: Unpack[SerebiiPokemongoEggsDefaultParams]) -> SerebiiPokemongoEggsResponse: ...
    @overload
    async def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_categories(self, **params: Unpack[SerebiiPokemongoEventCategoriesDefaultParams]) -> SerebiiPokemongoEventCategoriesResponse: ...
    @overload
    async def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_only_moves(self, **params: Unpack[SerebiiPokemongoEventOnlyMovesDefaultParams]) -> SerebiiPokemongoEventOnlyMovesResponse: ...
    @overload
    async def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_only_research(self, **params: Unpack[SerebiiPokemongoEventOnlyResearchDefaultParams]) -> SerebiiPokemongoEventOnlyResearchResponse: ...
    @overload
    async def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_events(self, **params: Unpack[SerebiiPokemongoEventsDefaultParams]) -> SerebiiPokemongoEventsResponse: ...
    @overload
    async def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_global(self, **params: Unpack[SerebiiPokemongoEventDetailGlobalDefaultParams]) -> SerebiiPokemongoEventDetailGlobalResponse: ...
    @overload
    async def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_hatch_day(self, **params: Unpack[SerebiiPokemongoEventDetailHatchDayDefaultParams]) -> SerebiiPokemongoEventDetailHatchDayResponse: ...
    @overload
    async def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_incense_day(self, **params: Unpack[SerebiiPokemongoEventDetailIncenseDayDefaultParams]) -> SerebiiPokemongoEventDetailIncenseDayResponse: ...
    @overload
    async def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_research_day(self, **params: Unpack[SerebiiPokemongoEventDetailResearchDayDefaultParams]) -> SerebiiPokemongoEventDetailResearchDayResponse: ...
    @overload
    async def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_max_battle_day(self, **params: Unpack[SerebiiPokemongoEventDetailMaxBattleDayDefaultParams]) -> SerebiiPokemongoEventDetailMaxBattleDayResponse: ...
    @overload
    async def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_page(self, **params: Unpack[SerebiiPokemongoPageDefaultParams]) -> SerebiiPokemongoPageResponse: ...
    @overload
    async def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_pokemon(self, **params: Unpack[SerebiiPokemongoPokemonDefaultParams]) -> SerebiiPokemongoPokemonResponse: ...
    @overload
    async def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_pokemon_list(self, **params: Unpack[SerebiiPokemongoPokemonListDefaultParams]) -> SerebiiPokemongoPokemonListResponse: ...
    @overload
    async def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_raid_bosses(self, **params: Unpack[SerebiiPokemongoRaidBossesDefaultParams]) -> SerebiiPokemongoRaidBossesResponse: ...
    @overload
    async def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_raid_day(self, **params: Unpack[SerebiiPokemongoEventDetailRaidDayDefaultParams]) -> SerebiiPokemongoEventDetailRaidDayResponse: ...
    @overload
    async def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_real_life(self, **params: Unpack[SerebiiPokemongoEventDetailRealLifeDefaultParams]) -> SerebiiPokemongoEventDetailRealLifeResponse: ...
    @overload
    async def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_spotlight_hours(self, **params: Unpack[SerebiiPokemongoSpotlightHoursDefaultParams]) -> SerebiiPokemongoSpotlightHoursResponse: ...
    @overload
    async def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_team_go_rocket(self, **params: Unpack[SerebiiPokemongoTeamGoRocketDefaultParams]) -> SerebiiPokemongoTeamGoRocketResponse: ...
    @overload
    async def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_event_detail_ticket(self, **params: Unpack[SerebiiPokemongoEventDetailTicketDefaultParams]) -> SerebiiPokemongoEventDetailTicketResponse: ...
    @overload
    async def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsTextResponseParams]) -> str: ...
    @overload
    async def pokemongo_unown_events(self, **params: Unpack[SerebiiPokemongoUnownEventsDefaultParams]) -> SerebiiPokemongoUnownEventsResponse: ...
    @overload
    async def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsTextResponseParams]) -> str: ...
    @overload
    async def scarletviolet_tera_raid_events(self, **params: Unpack[SerebiiScarletvioletTeraRaidEventsDefaultParams]) -> SerebiiScarletvioletTeraRaidEventsResponse: ...
    @overload
    async def serial_codes(self, **params: Unpack[SerebiiSerialCodesStreamParams]) -> BinaryIO: ...
    @overload
    async def serial_codes(self, **params: Unpack[SerebiiSerialCodesTextResponseParams]) -> str: ...
    @overload
    async def serial_codes(self, **params: Unpack[SerebiiSerialCodesDefaultParams]) -> SerebiiSerialCodesResponse: ...

SerebiiAbilitydexAbilityDefaultParams = TypedDict('SerebiiAbilitydexAbilityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ability': Required[str],
}, total=False)

SerebiiAbilitydexAbilityTextResponseParams = TypedDict('SerebiiAbilitydexAbilityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ability': Required[str],
}, total=False)

SerebiiAbilitydexAbilityStreamParams = TypedDict('SerebiiAbilitydexAbilityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ability': Required[str],
}, total=False)

SerebiiAbilitydexAbilityListDefaultParams = TypedDict('SerebiiAbilitydexAbilityListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiAbilitydexAbilityListTextResponseParams = TypedDict('SerebiiAbilitydexAbilityListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiAbilitydexAbilityListStreamParams = TypedDict('SerebiiAbilitydexAbilityListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiAttackdexMoveDefaultParams = TypedDict('SerebiiAttackdexMoveDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
    'move': Required[str],
}, total=False)

SerebiiAttackdexMoveTextResponseParams = TypedDict('SerebiiAttackdexMoveTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
    'move': Required[str],
}, total=False)

SerebiiAttackdexMoveStreamParams = TypedDict('SerebiiAttackdexMoveStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
    'move': Required[str],
}, total=False)

SerebiiAttackdexMoveListDefaultParams = TypedDict('SerebiiAttackdexMoveListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
}, total=False)

SerebiiAttackdexMoveListTextResponseParams = TypedDict('SerebiiAttackdexMoveListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
}, total=False)

SerebiiAttackdexMoveListStreamParams = TypedDict('SerebiiAttackdexMoveListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
}, total=False)

SerebiiItemdexItemDefaultParams = TypedDict('SerebiiItemdexItemDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item': Required[str],
}, total=False)

SerebiiItemdexItemTextResponseParams = TypedDict('SerebiiItemdexItemTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item': Required[str],
}, total=False)

SerebiiItemdexItemStreamParams = TypedDict('SerebiiItemdexItemStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item': Required[str],
}, total=False)

SerebiiItemdexItemListDefaultParams = TypedDict('SerebiiItemdexItemListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiItemdexItemListTextResponseParams = TypedDict('SerebiiItemdexItemListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiItemdexItemListStreamParams = TypedDict('SerebiiItemdexItemListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiNewsDefaultParams = TypedDict('SerebiiNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'month': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

SerebiiNewsTextResponseParams = TypedDict('SerebiiNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'month': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

SerebiiNewsStreamParams = TypedDict('SerebiiNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'month': NotRequired[str],
    'date': NotRequired[str],
}, total=False)

SerebiiPokedexPokemonDefaultParams = TypedDict('SerebiiPokedexPokemonDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
    'pokemon': Required[str],
}, total=False)

SerebiiPokedexPokemonTextResponseParams = TypedDict('SerebiiPokedexPokemonTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
    'pokemon': Required[str],
}, total=False)

SerebiiPokedexPokemonStreamParams = TypedDict('SerebiiPokedexPokemonStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
    'pokemon': Required[str],
}, total=False)

SerebiiPokedexPokemonListDefaultParams = TypedDict('SerebiiPokedexPokemonListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
}, total=False)

SerebiiPokedexPokemonListTextResponseParams = TypedDict('SerebiiPokedexPokemonListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
}, total=False)

SerebiiPokedexPokemonListStreamParams = TypedDict('SerebiiPokedexPokemonListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'edition': Required[Literal['rby', 'gs', 'rs', 'dp', 'bw', 'xy', 'sm', 'swsh', 'sv', 'champions']],
}, total=False)

SerebiiPokemongoEventDetailCommunityDayDefaultParams = TypedDict('SerebiiPokemongoEventDetailCommunityDayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailCommunityDayTextResponseParams = TypedDict('SerebiiPokemongoEventDetailCommunityDayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailCommunityDayStreamParams = TypedDict('SerebiiPokemongoEventDetailCommunityDayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEggsDefaultParams = TypedDict('SerebiiPokemongoEggsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoEggsTextResponseParams = TypedDict('SerebiiPokemongoEggsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoEggsStreamParams = TypedDict('SerebiiPokemongoEggsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiPokemongoEventCategoriesDefaultParams = TypedDict('SerebiiPokemongoEventCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoEventCategoriesTextResponseParams = TypedDict('SerebiiPokemongoEventCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoEventCategoriesStreamParams = TypedDict('SerebiiPokemongoEventCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiPokemongoEventOnlyMovesDefaultParams = TypedDict('SerebiiPokemongoEventOnlyMovesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoEventOnlyMovesTextResponseParams = TypedDict('SerebiiPokemongoEventOnlyMovesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoEventOnlyMovesStreamParams = TypedDict('SerebiiPokemongoEventOnlyMovesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiPokemongoEventOnlyResearchDefaultParams = TypedDict('SerebiiPokemongoEventOnlyResearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoEventOnlyResearchTextResponseParams = TypedDict('SerebiiPokemongoEventOnlyResearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoEventOnlyResearchStreamParams = TypedDict('SerebiiPokemongoEventOnlyResearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiPokemongoEventsDefaultParams = TypedDict('SerebiiPokemongoEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[Literal['events.shtml', 'reallifeevents.shtml', 'ticketevents.shtml', 'communityday.shtml', 'raidday.shtml', 'maxbattleday.shtml', 'incenseday.shtml', 'limitedresearchday.shtml', 'hatchday.shtml']],
}, total=False)

SerebiiPokemongoEventsTextResponseParams = TypedDict('SerebiiPokemongoEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[Literal['events.shtml', 'reallifeevents.shtml', 'ticketevents.shtml', 'communityday.shtml', 'raidday.shtml', 'maxbattleday.shtml', 'incenseday.shtml', 'limitedresearchday.shtml', 'hatchday.shtml']],
}, total=False)

SerebiiPokemongoEventsStreamParams = TypedDict('SerebiiPokemongoEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[Literal['events.shtml', 'reallifeevents.shtml', 'ticketevents.shtml', 'communityday.shtml', 'raidday.shtml', 'maxbattleday.shtml', 'incenseday.shtml', 'limitedresearchday.shtml', 'hatchday.shtml']],
}, total=False)

SerebiiPokemongoEventDetailGlobalDefaultParams = TypedDict('SerebiiPokemongoEventDetailGlobalDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailGlobalTextResponseParams = TypedDict('SerebiiPokemongoEventDetailGlobalTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailGlobalStreamParams = TypedDict('SerebiiPokemongoEventDetailGlobalStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailHatchDayDefaultParams = TypedDict('SerebiiPokemongoEventDetailHatchDayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailHatchDayTextResponseParams = TypedDict('SerebiiPokemongoEventDetailHatchDayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailHatchDayStreamParams = TypedDict('SerebiiPokemongoEventDetailHatchDayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailIncenseDayDefaultParams = TypedDict('SerebiiPokemongoEventDetailIncenseDayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailIncenseDayTextResponseParams = TypedDict('SerebiiPokemongoEventDetailIncenseDayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailIncenseDayStreamParams = TypedDict('SerebiiPokemongoEventDetailIncenseDayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailResearchDayDefaultParams = TypedDict('SerebiiPokemongoEventDetailResearchDayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailResearchDayTextResponseParams = TypedDict('SerebiiPokemongoEventDetailResearchDayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailResearchDayStreamParams = TypedDict('SerebiiPokemongoEventDetailResearchDayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailMaxBattleDayDefaultParams = TypedDict('SerebiiPokemongoEventDetailMaxBattleDayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailMaxBattleDayTextResponseParams = TypedDict('SerebiiPokemongoEventDetailMaxBattleDayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailMaxBattleDayStreamParams = TypedDict('SerebiiPokemongoEventDetailMaxBattleDayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoPageDefaultParams = TypedDict('SerebiiPokemongoPageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': Required[Literal['backgrounds', 'buddy', 'evolution', 'exclusives', 'fieldresearch', 'gobattleleague', 'items', 'masterworkresearch', 'maxbattles', 'medals', 'megaevolution', 'moves', 'seasons', 'shadowpokemon', 'shiny', 'specialresearch', 'stickers', 'teamgorockettakeovers', 'tms', 'todaysviewresearch', 'weather']],
}, total=False)

SerebiiPokemongoPageTextResponseParams = TypedDict('SerebiiPokemongoPageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': Required[Literal['backgrounds', 'buddy', 'evolution', 'exclusives', 'fieldresearch', 'gobattleleague', 'items', 'masterworkresearch', 'maxbattles', 'medals', 'megaevolution', 'moves', 'seasons', 'shadowpokemon', 'shiny', 'specialresearch', 'stickers', 'teamgorockettakeovers', 'tms', 'todaysviewresearch', 'weather']],
}, total=False)

SerebiiPokemongoPageStreamParams = TypedDict('SerebiiPokemongoPageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': Required[Literal['backgrounds', 'buddy', 'evolution', 'exclusives', 'fieldresearch', 'gobattleleague', 'items', 'masterworkresearch', 'maxbattles', 'medals', 'megaevolution', 'moves', 'seasons', 'shadowpokemon', 'shiny', 'specialresearch', 'stickers', 'teamgorockettakeovers', 'tms', 'todaysviewresearch', 'weather']],
}, total=False)

SerebiiPokemongoPokemonDefaultParams = TypedDict('SerebiiPokemongoPokemonDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'number': Required[str],
}, total=False)

SerebiiPokemongoPokemonTextResponseParams = TypedDict('SerebiiPokemongoPokemonTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'number': Required[str],
}, total=False)

SerebiiPokemongoPokemonStreamParams = TypedDict('SerebiiPokemongoPokemonStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'number': Required[str],
}, total=False)

SerebiiPokemongoPokemonListDefaultParams = TypedDict('SerebiiPokemongoPokemonListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoPokemonListTextResponseParams = TypedDict('SerebiiPokemongoPokemonListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoPokemonListStreamParams = TypedDict('SerebiiPokemongoPokemonListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiPokemongoRaidBossesDefaultParams = TypedDict('SerebiiPokemongoRaidBossesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoRaidBossesTextResponseParams = TypedDict('SerebiiPokemongoRaidBossesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoRaidBossesStreamParams = TypedDict('SerebiiPokemongoRaidBossesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiPokemongoEventDetailRaidDayDefaultParams = TypedDict('SerebiiPokemongoEventDetailRaidDayDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailRaidDayTextResponseParams = TypedDict('SerebiiPokemongoEventDetailRaidDayTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailRaidDayStreamParams = TypedDict('SerebiiPokemongoEventDetailRaidDayStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailRealLifeDefaultParams = TypedDict('SerebiiPokemongoEventDetailRealLifeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailRealLifeTextResponseParams = TypedDict('SerebiiPokemongoEventDetailRealLifeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailRealLifeStreamParams = TypedDict('SerebiiPokemongoEventDetailRealLifeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoSpotlightHoursDefaultParams = TypedDict('SerebiiPokemongoSpotlightHoursDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoSpotlightHoursTextResponseParams = TypedDict('SerebiiPokemongoSpotlightHoursTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoSpotlightHoursStreamParams = TypedDict('SerebiiPokemongoSpotlightHoursStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiPokemongoTeamGoRocketDefaultParams = TypedDict('SerebiiPokemongoTeamGoRocketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoTeamGoRocketTextResponseParams = TypedDict('SerebiiPokemongoTeamGoRocketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoTeamGoRocketStreamParams = TypedDict('SerebiiPokemongoTeamGoRocketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiPokemongoEventDetailTicketDefaultParams = TypedDict('SerebiiPokemongoEventDetailTicketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailTicketTextResponseParams = TypedDict('SerebiiPokemongoEventDetailTicketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoEventDetailTicketStreamParams = TypedDict('SerebiiPokemongoEventDetailTicketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'filename': Required[str],
}, total=False)

SerebiiPokemongoUnownEventsDefaultParams = TypedDict('SerebiiPokemongoUnownEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiPokemongoUnownEventsTextResponseParams = TypedDict('SerebiiPokemongoUnownEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiPokemongoUnownEventsStreamParams = TypedDict('SerebiiPokemongoUnownEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiScarletvioletTeraRaidEventsDefaultParams = TypedDict('SerebiiScarletvioletTeraRaidEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SerebiiScarletvioletTeraRaidEventsTextResponseParams = TypedDict('SerebiiScarletvioletTeraRaidEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SerebiiScarletvioletTeraRaidEventsStreamParams = TypedDict('SerebiiScarletvioletTeraRaidEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SerebiiSerialCodesDefaultParams = TypedDict('SerebiiSerialCodesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game': Required[Literal['scarletviolet', 'legendsz-a', 'pokemonchampions', 'pokemonpokopia', 'swordshield', 'brilliantdiamondshiningpearl', 'legendsarceus', 'letsgopikachueevee', 'ultrasunultramoon', 'sunmoon', 'xy']],
}, total=False)

SerebiiSerialCodesTextResponseParams = TypedDict('SerebiiSerialCodesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game': Required[Literal['scarletviolet', 'legendsz-a', 'pokemonchampions', 'pokemonpokopia', 'swordshield', 'brilliantdiamondshiningpearl', 'legendsarceus', 'letsgopikachueevee', 'ultrasunultramoon', 'sunmoon', 'xy']],
}, total=False)

SerebiiSerialCodesStreamParams = TypedDict('SerebiiSerialCodesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game': Required[Literal['scarletviolet', 'legendsz-a', 'pokemonchampions', 'pokemonpokopia', 'swordshield', 'brilliantdiamondshiningpearl', 'legendsarceus', 'letsgopikachueevee', 'ultrasunultramoon', 'sunmoon', 'xy']],
}, total=False)
