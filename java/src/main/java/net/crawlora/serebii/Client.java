package net.crawlora.serebii;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Serebii endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 32;
    public static final List<String> OPERATION_IDS = List.of(
            "serebii-abilitydex-ability",
            "serebii-abilitydex-ability-list",
            "serebii-attackdex-move",
            "serebii-attackdex-move-list",
            "serebii-itemdex-item",
            "serebii-itemdex-item-list",
            "serebii-news",
            "serebii-pokedex-pokemon",
            "serebii-pokedex-pokemon-list",
            "serebii-pokemongo-eggs",
            "serebii-pokemongo-event-categories",
            "serebii-pokemongo-event-detail-community-day",
            "serebii-pokemongo-event-detail-global",
            "serebii-pokemongo-event-detail-hatch-day",
            "serebii-pokemongo-event-detail-incense-day",
            "serebii-pokemongo-event-detail-max-battle-day",
            "serebii-pokemongo-event-detail-raid-day",
            "serebii-pokemongo-event-detail-real-life",
            "serebii-pokemongo-event-detail-research-day",
            "serebii-pokemongo-event-detail-ticket",
            "serebii-pokemongo-event-only-moves",
            "serebii-pokemongo-event-only-research",
            "serebii-pokemongo-events",
            "serebii-pokemongo-page",
            "serebii-pokemongo-pokemon",
            "serebii-pokemongo-pokemon-list",
            "serebii-pokemongo-raid-bosses",
            "serebii-pokemongo-spotlight-hours",
            "serebii-pokemongo-team-go-rocket",
            "serebii-pokemongo-unown-events",
            "serebii-scarletviolet-tera-raid-events",
            "serebii-serial-codes"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("serebii-abilitydex-ability", new Operation("serebii-abilitydex-ability", "GET", "/serebii/abilitydex/ability", Map.ofEntries(Map.entry("ability", new Param("ability", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-abilitydex-ability-list", new Operation("serebii-abilitydex-ability-list", "GET", "/serebii/abilitydex/ability-list", Map.of(), List.of("application/json")));
        operations.put("serebii-attackdex-move", new Operation("serebii-attackdex-move", "GET", "/serebii/attackdex/move", Map.ofEntries(Map.entry("edition", new Param("edition", "query", true, "string", List.of("rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"), "csv")), Map.entry("move", new Param("move", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-attackdex-move-list", new Operation("serebii-attackdex-move-list", "GET", "/serebii/attackdex/move-list", Map.ofEntries(Map.entry("edition", new Param("edition", "query", true, "string", List.of("rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"), "csv"))), List.of("application/json")));
        operations.put("serebii-itemdex-item", new Operation("serebii-itemdex-item", "GET", "/serebii/itemdex/item", Map.ofEntries(Map.entry("item", new Param("item", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-itemdex-item-list", new Operation("serebii-itemdex-item-list", "GET", "/serebii/itemdex/item-list", Map.of(), List.of("application/json")));
        operations.put("serebii-news", new Operation("serebii-news", "GET", "/serebii/news", Map.ofEntries(Map.entry("month", new Param("month", "query", false, "string", List.of(), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokedex-pokemon", new Operation("serebii-pokedex-pokemon", "GET", "/serebii/pokedex/pokemon", Map.ofEntries(Map.entry("edition", new Param("edition", "query", true, "string", List.of("rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"), "csv")), Map.entry("pokemon", new Param("pokemon", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokedex-pokemon-list", new Operation("serebii-pokedex-pokemon-list", "GET", "/serebii/pokedex/pokemon-list", Map.ofEntries(Map.entry("edition", new Param("edition", "query", true, "string", List.of("rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-community-day", new Operation("serebii-pokemongo-event-detail-community-day", "GET", "/serebii/pokemongo/communityday/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-eggs", new Operation("serebii-pokemongo-eggs", "GET", "/serebii/pokemongo/eggs", Map.of(), List.of("application/json")));
        operations.put("serebii-pokemongo-event-categories", new Operation("serebii-pokemongo-event-categories", "GET", "/serebii/pokemongo/event-categories", Map.of(), List.of("application/json")));
        operations.put("serebii-pokemongo-event-only-moves", new Operation("serebii-pokemongo-event-only-moves", "GET", "/serebii/pokemongo/event-only-moves", Map.of(), List.of("application/json")));
        operations.put("serebii-pokemongo-event-only-research", new Operation("serebii-pokemongo-event-only-research", "GET", "/serebii/pokemongo/event-only-research", Map.of(), List.of("application/json")));
        operations.put("serebii-pokemongo-events", new Operation("serebii-pokemongo-events", "GET", "/serebii/pokemongo/events", Map.ofEntries(Map.entry("category", new Param("category", "query", true, "string", List.of("events.shtml", "reallifeevents.shtml", "ticketevents.shtml", "communityday.shtml", "raidday.shtml", "maxbattleday.shtml", "incenseday.shtml", "limitedresearchday.shtml", "hatchday.shtml"), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-global", new Operation("serebii-pokemongo-event-detail-global", "GET", "/serebii/pokemongo/events/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-hatch-day", new Operation("serebii-pokemongo-event-detail-hatch-day", "GET", "/serebii/pokemongo/hatchday/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-incense-day", new Operation("serebii-pokemongo-event-detail-incense-day", "GET", "/serebii/pokemongo/incenseday/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-research-day", new Operation("serebii-pokemongo-event-detail-research-day", "GET", "/serebii/pokemongo/limitedresearchday/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-max-battle-day", new Operation("serebii-pokemongo-event-detail-max-battle-day", "GET", "/serebii/pokemongo/maxbattleday/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-page", new Operation("serebii-pokemongo-page", "GET", "/serebii/pokemongo/page", Map.ofEntries(Map.entry("page", new Param("page", "query", true, "string", List.of("backgrounds", "buddy", "evolution", "exclusives", "fieldresearch", "gobattleleague", "items", "masterworkresearch", "maxbattles", "medals", "megaevolution", "moves", "seasons", "shadowpokemon", "shiny", "specialresearch", "stickers", "teamgorockettakeovers", "tms", "todaysviewresearch", "weather"), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-pokemon", new Operation("serebii-pokemongo-pokemon", "GET", "/serebii/pokemongo/pokemon", Map.ofEntries(Map.entry("number", new Param("number", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-pokemon-list", new Operation("serebii-pokemongo-pokemon-list", "GET", "/serebii/pokemongo/pokemon-list", Map.of(), List.of("application/json")));
        operations.put("serebii-pokemongo-raid-bosses", new Operation("serebii-pokemongo-raid-bosses", "GET", "/serebii/pokemongo/raid-bosses", Map.of(), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-raid-day", new Operation("serebii-pokemongo-event-detail-raid-day", "GET", "/serebii/pokemongo/raidday/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-real-life", new Operation("serebii-pokemongo-event-detail-real-life", "GET", "/serebii/pokemongo/reallifeevents/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-spotlight-hours", new Operation("serebii-pokemongo-spotlight-hours", "GET", "/serebii/pokemongo/spotlight-hours", Map.of(), List.of("application/json")));
        operations.put("serebii-pokemongo-team-go-rocket", new Operation("serebii-pokemongo-team-go-rocket", "GET", "/serebii/pokemongo/team-go-rocket", Map.of(), List.of("application/json")));
        operations.put("serebii-pokemongo-event-detail-ticket", new Operation("serebii-pokemongo-event-detail-ticket", "GET", "/serebii/pokemongo/ticketevents/{filename}", Map.ofEntries(Map.entry("filename", new Param("filename", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("serebii-pokemongo-unown-events", new Operation("serebii-pokemongo-unown-events", "GET", "/serebii/pokemongo/unown-events", Map.of(), List.of("application/json")));
        operations.put("serebii-scarletviolet-tera-raid-events", new Operation("serebii-scarletviolet-tera-raid-events", "GET", "/serebii/scarletviolet/tera-raid-events", Map.of(), List.of("application/json")));
        operations.put("serebii-serial-codes", new Operation("serebii-serial-codes", "GET", "/serebii/serial-codes", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of("scarletviolet", "legendsz-a", "pokemonchampions", "pokemonpokopia", "swordshield", "brilliantdiamondshiningpearl", "legendsarceus", "letsgopikachueevee", "ultrasunultramoon", "sunmoon", "xy"), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Serebii operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object abilitydexAbility(Map<String, ?> params) { return request("serebii-abilitydex-ability", params); }
    public Object abilitydexAbilityList(Map<String, ?> params) { return request("serebii-abilitydex-ability-list", params); }
    public Object attackdexMove(Map<String, ?> params) { return request("serebii-attackdex-move", params); }
    public Object attackdexMoveList(Map<String, ?> params) { return request("serebii-attackdex-move-list", params); }
    public Object itemdexItem(Map<String, ?> params) { return request("serebii-itemdex-item", params); }
    public Object itemdexItemList(Map<String, ?> params) { return request("serebii-itemdex-item-list", params); }
    public Object news(Map<String, ?> params) { return request("serebii-news", params); }
    public Object pokedexPokemon(Map<String, ?> params) { return request("serebii-pokedex-pokemon", params); }
    public Object pokedexPokemonList(Map<String, ?> params) { return request("serebii-pokedex-pokemon-list", params); }
    public Object pokemongoEventDetailCommunityDay(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-community-day", params); }
    public Object pokemongoEggs(Map<String, ?> params) { return request("serebii-pokemongo-eggs", params); }
    public Object pokemongoEventCategories(Map<String, ?> params) { return request("serebii-pokemongo-event-categories", params); }
    public Object pokemongoEventOnlyMoves(Map<String, ?> params) { return request("serebii-pokemongo-event-only-moves", params); }
    public Object pokemongoEventOnlyResearch(Map<String, ?> params) { return request("serebii-pokemongo-event-only-research", params); }
    public Object pokemongoEvents(Map<String, ?> params) { return request("serebii-pokemongo-events", params); }
    public Object pokemongoEventDetailGlobal(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-global", params); }
    public Object pokemongoEventDetailHatchDay(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-hatch-day", params); }
    public Object pokemongoEventDetailIncenseDay(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-incense-day", params); }
    public Object pokemongoEventDetailResearchDay(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-research-day", params); }
    public Object pokemongoEventDetailMaxBattleDay(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-max-battle-day", params); }
    public Object pokemongoPage(Map<String, ?> params) { return request("serebii-pokemongo-page", params); }
    public Object pokemongoPokemon(Map<String, ?> params) { return request("serebii-pokemongo-pokemon", params); }
    public Object pokemongoPokemonList(Map<String, ?> params) { return request("serebii-pokemongo-pokemon-list", params); }
    public Object pokemongoRaidBosses(Map<String, ?> params) { return request("serebii-pokemongo-raid-bosses", params); }
    public Object pokemongoEventDetailRaidDay(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-raid-day", params); }
    public Object pokemongoEventDetailRealLife(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-real-life", params); }
    public Object pokemongoSpotlightHours(Map<String, ?> params) { return request("serebii-pokemongo-spotlight-hours", params); }
    public Object pokemongoTeamGoRocket(Map<String, ?> params) { return request("serebii-pokemongo-team-go-rocket", params); }
    public Object pokemongoEventDetailTicket(Map<String, ?> params) { return request("serebii-pokemongo-event-detail-ticket", params); }
    public Object pokemongoUnownEvents(Map<String, ?> params) { return request("serebii-pokemongo-unown-events", params); }
    public Object scarletvioletTeraRaidEvents(Map<String, ?> params) { return request("serebii-scarletviolet-tera-raid-events", params); }
    public Object serialCodes(Map<String, ?> params) { return request("serebii-serial-codes", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
