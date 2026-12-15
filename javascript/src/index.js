import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SerebiiClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-serebii-js/0.1.0" });
    this["abilitydexAbility"] = (...args) => this.request("serebii-abilitydex-ability", ...args);
    this["abilitydexAbilityList"] = (...args) => this.request("serebii-abilitydex-ability-list", ...args);
    this["attackdexMove"] = (...args) => this.request("serebii-attackdex-move", ...args);
    this["attackdexMoveList"] = (...args) => this.request("serebii-attackdex-move-list", ...args);
    this["itemdexItem"] = (...args) => this.request("serebii-itemdex-item", ...args);
    this["itemdexItemList"] = (...args) => this.request("serebii-itemdex-item-list", ...args);
    this["news"] = (...args) => this.request("serebii-news", ...args);
    this["pokedexPokemon"] = (...args) => this.request("serebii-pokedex-pokemon", ...args);
    this["pokedexPokemonList"] = (...args) => this.request("serebii-pokedex-pokemon-list", ...args);
    this["pokemongoEventDetailCommunityDay"] = (...args) => this.request("serebii-pokemongo-event-detail-community-day", ...args);
    this["pokemongoEggs"] = (...args) => this.request("serebii-pokemongo-eggs", ...args);
    this["pokemongoEventCategories"] = (...args) => this.request("serebii-pokemongo-event-categories", ...args);
    this["pokemongoEventOnlyMoves"] = (...args) => this.request("serebii-pokemongo-event-only-moves", ...args);
    this["pokemongoEventOnlyResearch"] = (...args) => this.request("serebii-pokemongo-event-only-research", ...args);
    this["pokemongoEvents"] = (...args) => this.request("serebii-pokemongo-events", ...args);
    this["pokemongoEventDetailGlobal"] = (...args) => this.request("serebii-pokemongo-event-detail-global", ...args);
    this["pokemongoEventDetailHatchDay"] = (...args) => this.request("serebii-pokemongo-event-detail-hatch-day", ...args);
    this["pokemongoEventDetailIncenseDay"] = (...args) => this.request("serebii-pokemongo-event-detail-incense-day", ...args);
    this["pokemongoEventDetailResearchDay"] = (...args) => this.request("serebii-pokemongo-event-detail-research-day", ...args);
    this["pokemongoEventDetailMaxBattleDay"] = (...args) => this.request("serebii-pokemongo-event-detail-max-battle-day", ...args);
    this["pokemongoPage"] = (...args) => this.request("serebii-pokemongo-page", ...args);
    this["pokemongoPokemon"] = (...args) => this.request("serebii-pokemongo-pokemon", ...args);
    this["pokemongoPokemonList"] = (...args) => this.request("serebii-pokemongo-pokemon-list", ...args);
    this["pokemongoRaidBosses"] = (...args) => this.request("serebii-pokemongo-raid-bosses", ...args);
    this["pokemongoEventDetailRaidDay"] = (...args) => this.request("serebii-pokemongo-event-detail-raid-day", ...args);
    this["pokemongoEventDetailRealLife"] = (...args) => this.request("serebii-pokemongo-event-detail-real-life", ...args);
    this["pokemongoSpotlightHours"] = (...args) => this.request("serebii-pokemongo-spotlight-hours", ...args);
    this["pokemongoTeamGoRocket"] = (...args) => this.request("serebii-pokemongo-team-go-rocket", ...args);
    this["pokemongoEventDetailTicket"] = (...args) => this.request("serebii-pokemongo-event-detail-ticket", ...args);
    this["pokemongoUnownEvents"] = (...args) => this.request("serebii-pokemongo-unown-events", ...args);
    this["scarletvioletTeraRaidEvents"] = (...args) => this.request("serebii-scarletviolet-tera-raid-events", ...args);
    this["serialCodes"] = (...args) => this.request("serebii-serial-codes", ...args);
  }
}

export { SerebiiClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SerebiiClient;
