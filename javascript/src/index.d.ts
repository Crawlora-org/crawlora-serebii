import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SerebiiClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  abilitydexAbility(params: OperationParamsMap["serebii-abilitydex-ability"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  abilitydexAbilityList(params?: OperationParamsMap["serebii-abilitydex-ability-list"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attackdexMove(params: OperationParamsMap["serebii-attackdex-move"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  attackdexMoveList(params: OperationParamsMap["serebii-attackdex-move-list"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemdexItem(params: OperationParamsMap["serebii-itemdex-item"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  itemdexItemList(params?: OperationParamsMap["serebii-itemdex-item-list"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params?: OperationParamsMap["serebii-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokedexPokemon(params: OperationParamsMap["serebii-pokedex-pokemon"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokedexPokemonList(params: OperationParamsMap["serebii-pokedex-pokemon-list"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailCommunityDay(params: OperationParamsMap["serebii-pokemongo-event-detail-community-day"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEggs(params?: OperationParamsMap["serebii-pokemongo-eggs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventCategories(params?: OperationParamsMap["serebii-pokemongo-event-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventOnlyMoves(params?: OperationParamsMap["serebii-pokemongo-event-only-moves"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventOnlyResearch(params?: OperationParamsMap["serebii-pokemongo-event-only-research"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEvents(params: OperationParamsMap["serebii-pokemongo-events"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailGlobal(params: OperationParamsMap["serebii-pokemongo-event-detail-global"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailHatchDay(params: OperationParamsMap["serebii-pokemongo-event-detail-hatch-day"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailIncenseDay(params: OperationParamsMap["serebii-pokemongo-event-detail-incense-day"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailResearchDay(params: OperationParamsMap["serebii-pokemongo-event-detail-research-day"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailMaxBattleDay(params: OperationParamsMap["serebii-pokemongo-event-detail-max-battle-day"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoPage(params: OperationParamsMap["serebii-pokemongo-page"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoPokemon(params: OperationParamsMap["serebii-pokemongo-pokemon"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoPokemonList(params?: OperationParamsMap["serebii-pokemongo-pokemon-list"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoRaidBosses(params?: OperationParamsMap["serebii-pokemongo-raid-bosses"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailRaidDay(params: OperationParamsMap["serebii-pokemongo-event-detail-raid-day"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailRealLife(params: OperationParamsMap["serebii-pokemongo-event-detail-real-life"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoSpotlightHours(params?: OperationParamsMap["serebii-pokemongo-spotlight-hours"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoTeamGoRocket(params?: OperationParamsMap["serebii-pokemongo-team-go-rocket"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoEventDetailTicket(params: OperationParamsMap["serebii-pokemongo-event-detail-ticket"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pokemongoUnownEvents(params?: OperationParamsMap["serebii-pokemongo-unown-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scarletvioletTeraRaidEvents(params?: OperationParamsMap["serebii-scarletviolet-tera-raid-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  serialCodes(params: OperationParamsMap["serebii-serial-codes"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  abilitydexAbility(params: OperationParamsMap["serebii-abilitydex-ability"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  abilitydexAbilityList(params?: OperationParamsMap["serebii-abilitydex-ability-list"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attackdexMove(params: OperationParamsMap["serebii-attackdex-move"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  attackdexMoveList(params: OperationParamsMap["serebii-attackdex-move-list"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemdexItem(params: OperationParamsMap["serebii-itemdex-item"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  itemdexItemList(params?: OperationParamsMap["serebii-itemdex-item-list"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params?: OperationParamsMap["serebii-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokedexPokemon(params: OperationParamsMap["serebii-pokedex-pokemon"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokedexPokemonList(params: OperationParamsMap["serebii-pokedex-pokemon-list"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailCommunityDay(params: OperationParamsMap["serebii-pokemongo-event-detail-community-day"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEggs(params?: OperationParamsMap["serebii-pokemongo-eggs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventCategories(params?: OperationParamsMap["serebii-pokemongo-event-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventOnlyMoves(params?: OperationParamsMap["serebii-pokemongo-event-only-moves"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventOnlyResearch(params?: OperationParamsMap["serebii-pokemongo-event-only-research"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEvents(params: OperationParamsMap["serebii-pokemongo-events"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailGlobal(params: OperationParamsMap["serebii-pokemongo-event-detail-global"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailHatchDay(params: OperationParamsMap["serebii-pokemongo-event-detail-hatch-day"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailIncenseDay(params: OperationParamsMap["serebii-pokemongo-event-detail-incense-day"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailResearchDay(params: OperationParamsMap["serebii-pokemongo-event-detail-research-day"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailMaxBattleDay(params: OperationParamsMap["serebii-pokemongo-event-detail-max-battle-day"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoPage(params: OperationParamsMap["serebii-pokemongo-page"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoPokemon(params: OperationParamsMap["serebii-pokemongo-pokemon"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoPokemonList(params?: OperationParamsMap["serebii-pokemongo-pokemon-list"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoRaidBosses(params?: OperationParamsMap["serebii-pokemongo-raid-bosses"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailRaidDay(params: OperationParamsMap["serebii-pokemongo-event-detail-raid-day"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailRealLife(params: OperationParamsMap["serebii-pokemongo-event-detail-real-life"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoSpotlightHours(params?: OperationParamsMap["serebii-pokemongo-spotlight-hours"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoTeamGoRocket(params?: OperationParamsMap["serebii-pokemongo-team-go-rocket"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoEventDetailTicket(params: OperationParamsMap["serebii-pokemongo-event-detail-ticket"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pokemongoUnownEvents(params?: OperationParamsMap["serebii-pokemongo-unown-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scarletvioletTeraRaidEvents(params?: OperationParamsMap["serebii-scarletviolet-tera-raid-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  serialCodes(params: OperationParamsMap["serebii-serial-codes"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  abilitydexAbility(...args: OperationRequestArgs<"serebii-abilitydex-ability">): Promise<OperationResponseMap["serebii-abilitydex-ability"]>;
  abilitydexAbilityList(...args: OperationRequestArgs<"serebii-abilitydex-ability-list">): Promise<OperationResponseMap["serebii-abilitydex-ability-list"]>;
  attackdexMove(...args: OperationRequestArgs<"serebii-attackdex-move">): Promise<OperationResponseMap["serebii-attackdex-move"]>;
  attackdexMoveList(...args: OperationRequestArgs<"serebii-attackdex-move-list">): Promise<OperationResponseMap["serebii-attackdex-move-list"]>;
  itemdexItem(...args: OperationRequestArgs<"serebii-itemdex-item">): Promise<OperationResponseMap["serebii-itemdex-item"]>;
  itemdexItemList(...args: OperationRequestArgs<"serebii-itemdex-item-list">): Promise<OperationResponseMap["serebii-itemdex-item-list"]>;
  news(...args: OperationRequestArgs<"serebii-news">): Promise<OperationResponseMap["serebii-news"]>;
  pokedexPokemon(...args: OperationRequestArgs<"serebii-pokedex-pokemon">): Promise<OperationResponseMap["serebii-pokedex-pokemon"]>;
  pokedexPokemonList(...args: OperationRequestArgs<"serebii-pokedex-pokemon-list">): Promise<OperationResponseMap["serebii-pokedex-pokemon-list"]>;
  pokemongoEventDetailCommunityDay(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-community-day">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-community-day"]>;
  pokemongoEggs(...args: OperationRequestArgs<"serebii-pokemongo-eggs">): Promise<OperationResponseMap["serebii-pokemongo-eggs"]>;
  pokemongoEventCategories(...args: OperationRequestArgs<"serebii-pokemongo-event-categories">): Promise<OperationResponseMap["serebii-pokemongo-event-categories"]>;
  pokemongoEventOnlyMoves(...args: OperationRequestArgs<"serebii-pokemongo-event-only-moves">): Promise<OperationResponseMap["serebii-pokemongo-event-only-moves"]>;
  pokemongoEventOnlyResearch(...args: OperationRequestArgs<"serebii-pokemongo-event-only-research">): Promise<OperationResponseMap["serebii-pokemongo-event-only-research"]>;
  pokemongoEvents(...args: OperationRequestArgs<"serebii-pokemongo-events">): Promise<OperationResponseMap["serebii-pokemongo-events"]>;
  pokemongoEventDetailGlobal(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-global">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-global"]>;
  pokemongoEventDetailHatchDay(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-hatch-day">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-hatch-day"]>;
  pokemongoEventDetailIncenseDay(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-incense-day">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-incense-day"]>;
  pokemongoEventDetailResearchDay(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-research-day">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-research-day"]>;
  pokemongoEventDetailMaxBattleDay(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-max-battle-day">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-max-battle-day"]>;
  pokemongoPage(...args: OperationRequestArgs<"serebii-pokemongo-page">): Promise<OperationResponseMap["serebii-pokemongo-page"]>;
  pokemongoPokemon(...args: OperationRequestArgs<"serebii-pokemongo-pokemon">): Promise<OperationResponseMap["serebii-pokemongo-pokemon"]>;
  pokemongoPokemonList(...args: OperationRequestArgs<"serebii-pokemongo-pokemon-list">): Promise<OperationResponseMap["serebii-pokemongo-pokemon-list"]>;
  pokemongoRaidBosses(...args: OperationRequestArgs<"serebii-pokemongo-raid-bosses">): Promise<OperationResponseMap["serebii-pokemongo-raid-bosses"]>;
  pokemongoEventDetailRaidDay(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-raid-day">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-raid-day"]>;
  pokemongoEventDetailRealLife(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-real-life">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-real-life"]>;
  pokemongoSpotlightHours(...args: OperationRequestArgs<"serebii-pokemongo-spotlight-hours">): Promise<OperationResponseMap["serebii-pokemongo-spotlight-hours"]>;
  pokemongoTeamGoRocket(...args: OperationRequestArgs<"serebii-pokemongo-team-go-rocket">): Promise<OperationResponseMap["serebii-pokemongo-team-go-rocket"]>;
  pokemongoEventDetailTicket(...args: OperationRequestArgs<"serebii-pokemongo-event-detail-ticket">): Promise<OperationResponseMap["serebii-pokemongo-event-detail-ticket"]>;
  pokemongoUnownEvents(...args: OperationRequestArgs<"serebii-pokemongo-unown-events">): Promise<OperationResponseMap["serebii-pokemongo-unown-events"]>;
  scarletvioletTeraRaidEvents(...args: OperationRequestArgs<"serebii-scarletviolet-tera-raid-events">): Promise<OperationResponseMap["serebii-scarletviolet-tera-raid-events"]>;
  serialCodes(...args: OperationRequestArgs<"serebii-serial-codes">): Promise<OperationResponseMap["serebii-serial-codes"]>;
}
export { SerebiiClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SerebiiClient;
