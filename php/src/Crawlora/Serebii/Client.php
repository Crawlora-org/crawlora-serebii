<?php

declare(strict_types=1);

namespace Crawlora\Serebii;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'serebii';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 32;
    public const OPERATION_IDS = ["serebii-abilitydex-ability", "serebii-abilitydex-ability-list", "serebii-attackdex-move", "serebii-attackdex-move-list", "serebii-itemdex-item", "serebii-itemdex-item-list", "serebii-news", "serebii-pokedex-pokemon", "serebii-pokedex-pokemon-list", "serebii-pokemongo-eggs", "serebii-pokemongo-event-categories", "serebii-pokemongo-event-detail-community-day", "serebii-pokemongo-event-detail-global", "serebii-pokemongo-event-detail-hatch-day", "serebii-pokemongo-event-detail-incense-day", "serebii-pokemongo-event-detail-max-battle-day", "serebii-pokemongo-event-detail-raid-day", "serebii-pokemongo-event-detail-real-life", "serebii-pokemongo-event-detail-research-day", "serebii-pokemongo-event-detail-ticket", "serebii-pokemongo-event-only-moves", "serebii-pokemongo-event-only-research", "serebii-pokemongo-events", "serebii-pokemongo-page", "serebii-pokemongo-pokemon", "serebii-pokemongo-pokemon-list", "serebii-pokemongo-raid-bosses", "serebii-pokemongo-spotlight-hours", "serebii-pokemongo-team-go-rocket", "serebii-pokemongo-unown-events", "serebii-scarletviolet-tera-raid-events", "serebii-serial-codes"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"serebii-abilitydex-ability": {"bodyParam": null, "bodyRequired": false, "id": "serebii-abilitydex-ability", "method": "GET", "params": [{"description": "Ability id from serebii-abilitydex-ability-list, for example static", "in": "query", "name": "ability", "required": true, "type": "string", "x-example": "static"}], "path": "/serebii/abilitydex/ability", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ability", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-abilitydex-ability-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-abilitydex-ability-list", "method": "GET", "params": [], "path": "/serebii/abilitydex/ability-list", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-attackdex-move": {"bodyParam": null, "bodyRequired": false, "id": "serebii-attackdex-move", "method": "GET", "params": [{"description": "AttackDex edition (generation)", "enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string", "x-example": "sv"}, {"description": "Move id from serebii-attackdex-move-list, for example thunderbolt", "in": "query", "name": "move", "required": true, "type": "string", "x-example": "thunderbolt"}], "path": "/serebii/attackdex/move", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string"}, {"in": "query", "name": "move", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-attackdex-move-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-attackdex-move-list", "method": "GET", "params": [{"description": "AttackDex edition (generation)", "enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string", "x-example": "sv"}], "path": "/serebii/attackdex/move-list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-itemdex-item": {"bodyParam": null, "bodyRequired": false, "id": "serebii-itemdex-item", "method": "GET", "params": [{"description": "Item id from serebii-itemdex-item-list, for example leftovers", "in": "query", "name": "item", "required": true, "type": "string", "x-example": "leftovers"}], "path": "/serebii/itemdex/item", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-itemdex-item-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-itemdex-item-list", "method": "GET", "params": [], "path": "/serebii/itemdex/item-list", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-news": {"bodyParam": null, "bodyRequired": false, "id": "serebii-news", "method": "GET", "params": [{"description": "Archive month as YYYY-MM, 2008-07 or later; cannot be combined with date", "in": "query", "name": "month", "type": "string"}, {"description": "Single day as YYYY-MM-DD; cannot be combined with month", "in": "query", "name": "date", "type": "string"}], "path": "/serebii/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "month", "type": "string"}, {"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokedex-pokemon": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokedex-pokemon", "method": "GET", "params": [{"description": "Pokédex edition", "enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string", "x-example": "sv"}, {"description": "Species id from serebii-pokedex-pokemon-list: 025 for rby-sm, pikachu for swsh, sv and champions", "in": "query", "name": "pokemon", "required": true, "type": "string", "x-example": "pikachu"}], "path": "/serebii/pokedex/pokemon", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string"}, {"in": "query", "name": "pokemon", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokedex-pokemon-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokedex-pokemon-list", "method": "GET", "params": [{"description": "Pokédex edition", "enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string", "x-example": "sv"}], "path": "/serebii/pokedex/pokemon-list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-eggs": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-eggs", "method": "GET", "params": [], "path": "/serebii/pokemongo/eggs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-categories": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-categories", "method": "GET", "params": [], "path": "/serebii/pokemongo/event-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-community-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-community-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Community Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "november2026.shtml"}], "path": "/serebii/pokemongo/communityday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-global": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-global", "method": "GET", "params": [{"description": "Native event page filename returned by the Global Events list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "worldspaceweek.shtml"}], "path": "/serebii/pokemongo/events/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-hatch-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-hatch-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Hatch Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "sandileday.shtml"}], "path": "/serebii/pokemongo/hatchday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-incense-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-incense-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Incense Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "skorupiday.shtml"}], "path": "/serebii/pokemongo/incenseday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-max-battle-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-max-battle-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Max Battle Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "eternatusreturns.shtml"}], "path": "/serebii/pokemongo/maxbattleday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-raid-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-raid-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Raid Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "megachandelureday.shtml"}], "path": "/serebii/pokemongo/raidday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-real-life": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-real-life", "method": "GET", "params": [{"description": "Native event page filename returned by the Real Life Events list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "pokexcitingtaipei.shtml"}], "path": "/serebii/pokemongo/reallifeevents/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-research-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-research-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Research Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "celestialday.shtml"}], "path": "/serebii/pokemongo/limitedresearchday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-ticket": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-ticket", "method": "GET", "params": [{"description": "Native event page filename returned by the Ticket Events list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "pokemongofest2023.shtml"}], "path": "/serebii/pokemongo/ticketevents/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-only-moves": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-only-moves", "method": "GET", "params": [], "path": "/serebii/pokemongo/event-only-moves", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-only-research": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-only-research", "method": "GET", "params": [], "path": "/serebii/pokemongo/event-only-research", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-events": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-events", "method": "GET", "params": [{"description": "Native event page filename from event-categories", "enum": ["events.shtml", "reallifeevents.shtml", "ticketevents.shtml", "communityday.shtml", "raidday.shtml", "maxbattleday.shtml", "incenseday.shtml", "limitedresearchday.shtml", "hatchday.shtml"], "in": "query", "name": "category", "required": true, "type": "string", "x-example": "events.shtml"}], "path": "/serebii/pokemongo/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["events.shtml", "reallifeevents.shtml", "ticketevents.shtml", "communityday.shtml", "raidday.shtml", "maxbattleday.shtml", "incenseday.shtml", "limitedresearchday.shtml", "hatchday.shtml"], "in": "query", "name": "category", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-page": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-page", "method": "GET", "params": [{"description": "Pokémon GO list page (the Serebii file name under /pokemongo/)", "enum": ["backgrounds", "buddy", "evolution", "exclusives", "fieldresearch", "gobattleleague", "items", "masterworkresearch", "maxbattles", "medals", "megaevolution", "moves", "seasons", "shadowpokemon", "shiny", "specialresearch", "stickers", "teamgorockettakeovers", "tms", "todaysviewresearch", "weather"], "in": "query", "name": "page", "required": true, "type": "string", "x-example": "shiny"}], "path": "/serebii/pokemongo/page", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["backgrounds", "buddy", "evolution", "exclusives", "fieldresearch", "gobattleleague", "items", "masterworkresearch", "maxbattles", "medals", "megaevolution", "moves", "seasons", "shadowpokemon", "shiny", "specialresearch", "stickers", "teamgorockettakeovers", "tms", "todaysviewresearch", "weather"], "in": "query", "name": "page", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-pokemon": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-pokemon", "method": "GET", "params": [{"description": "National Dex number from serebii-pokemongo-pokemon-list, for example 025 or 1000", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "025"}], "path": "/serebii/pokemongo/pokemon", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "number", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-pokemon-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-pokemon-list", "method": "GET", "params": [], "path": "/serebii/pokemongo/pokemon-list", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-raid-bosses": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-raid-bosses", "method": "GET", "params": [], "path": "/serebii/pokemongo/raid-bosses", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-spotlight-hours": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-spotlight-hours", "method": "GET", "params": [], "path": "/serebii/pokemongo/spotlight-hours", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-team-go-rocket": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-team-go-rocket", "method": "GET", "params": [], "path": "/serebii/pokemongo/team-go-rocket", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-unown-events": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-unown-events", "method": "GET", "params": [], "path": "/serebii/pokemongo/unown-events", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-scarletviolet-tera-raid-events": {"bodyParam": null, "bodyRequired": false, "id": "serebii-scarletviolet-tera-raid-events", "method": "GET", "params": [], "path": "/serebii/scarletviolet/tera-raid-events", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-serial-codes": {"bodyParam": null, "bodyRequired": false, "id": "serebii-serial-codes", "method": "GET", "params": [{"description": "Game section", "enum": ["scarletviolet", "legendsz-a", "pokemonchampions", "pokemonpokopia", "swordshield", "brilliantdiamondshiningpearl", "legendsarceus", "letsgopikachueevee", "ultrasunultramoon", "sunmoon", "xy"], "in": "query", "name": "game", "required": true, "type": "string", "x-example": "scarletviolet"}], "path": "/serebii/serial-codes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["scarletviolet", "legendsz-a", "pokemonchampions", "pokemonpokopia", "swordshield", "brilliantdiamondshiningpearl", "legendsarceus", "letsgopikachueevee", "ultrasunultramoon", "sunmoon", "xy"], "in": "query", "name": "game", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-serebii-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function abilitydex_ability(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-abilitydex-ability", $params, $responseType);
    }
    public function abilitydex_ability_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-abilitydex-ability-list", $params, $responseType);
    }
    public function attackdex_move(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-attackdex-move", $params, $responseType);
    }
    public function attackdex_move_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-attackdex-move-list", $params, $responseType);
    }
    public function itemdex_item(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-itemdex-item", $params, $responseType);
    }
    public function itemdex_item_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-itemdex-item-list", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-news", $params, $responseType);
    }
    public function pokedex_pokemon(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokedex-pokemon", $params, $responseType);
    }
    public function pokedex_pokemon_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokedex-pokemon-list", $params, $responseType);
    }
    public function pokemongo_event_detail_community_day(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-community-day", $params, $responseType);
    }
    public function pokemongo_eggs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-eggs", $params, $responseType);
    }
    public function pokemongo_event_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-categories", $params, $responseType);
    }
    public function pokemongo_event_only_moves(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-only-moves", $params, $responseType);
    }
    public function pokemongo_event_only_research(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-only-research", $params, $responseType);
    }
    public function pokemongo_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-events", $params, $responseType);
    }
    public function pokemongo_event_detail_global(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-global", $params, $responseType);
    }
    public function pokemongo_event_detail_hatch_day(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-hatch-day", $params, $responseType);
    }
    public function pokemongo_event_detail_incense_day(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-incense-day", $params, $responseType);
    }
    public function pokemongo_event_detail_research_day(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-research-day", $params, $responseType);
    }
    public function pokemongo_event_detail_max_battle_day(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-max-battle-day", $params, $responseType);
    }
    public function pokemongo_page(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-page", $params, $responseType);
    }
    public function pokemongo_pokemon(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-pokemon", $params, $responseType);
    }
    public function pokemongo_pokemon_list(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-pokemon-list", $params, $responseType);
    }
    public function pokemongo_raid_bosses(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-raid-bosses", $params, $responseType);
    }
    public function pokemongo_event_detail_raid_day(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-raid-day", $params, $responseType);
    }
    public function pokemongo_event_detail_real_life(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-real-life", $params, $responseType);
    }
    public function pokemongo_spotlight_hours(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-spotlight-hours", $params, $responseType);
    }
    public function pokemongo_team_go_rocket(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-team-go-rocket", $params, $responseType);
    }
    public function pokemongo_event_detail_ticket(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-event-detail-ticket", $params, $responseType);
    }
    public function pokemongo_unown_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-pokemongo-unown-events", $params, $responseType);
    }
    public function scarletviolet_tera_raid_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-scarletviolet-tera-raid-events", $params, $responseType);
    }
    public function serial_codes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("serebii-serial-codes", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
