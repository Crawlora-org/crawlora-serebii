import { SerebiiClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SerebiiClient({ apiKey });

  const abilitydexAbilityList = await client.abilitydexAbilityList({  });
  console.log("abilitydexAbilityList", abilitydexAbilityList);
  const pokemongoPokemon = await client.pokemongoPokemon({ number: "025" });
  console.log("pokemongoPokemon", pokemongoPokemon);
