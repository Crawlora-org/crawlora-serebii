import { SerebiiClient } from "../src/index.js";

const client = new SerebiiClient({ apiKey: "test-key" });
void client.abilitydexAbility({"ability": "sample"});
void client.request("serebii-abilitydex-ability", {"ability": "sample"});
const streamResponse: Promise<Response> = client.request("serebii-abilitydex-ability", {"ability": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("serebii-abilitydex-ability", {"ability": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.abilitydexAbility({"ability": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("serebii-abilitydex-ability", {"ability": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("serebii-abilitydex-ability", {"ability": "sample"}, { responseType: "text" });
void rawText;


void client.abilitydexAbilityList();
void client.request("serebii-abilitydex-ability-list");
// @ts-expect-error The selected operation requires its documented params.
void client.abilitydexAbility();
