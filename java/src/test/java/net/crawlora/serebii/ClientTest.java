package net.crawlora.serebii;

import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class ClientTest {
    private HttpServer server;
    private volatile int status = 200;
    private volatile String contentType = "application/json";
    private volatile String body = "{\"ok\":true}";
    private volatile long delayMillis;
    private final AtomicReference<String> seenKey = new AtomicReference<>();
    private final AtomicReference<String> seenUri = new AtomicReference<>();
    private String baseUrl;

    @BeforeEach void startServer() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            seenKey.set(exchange.getRequestHeaders().getFirst("x-api-key"));
            seenUri.set(exchange.getRequestURI().toASCIIString());
            try { if (delayMillis > 0) Thread.sleep(delayMillis); }
            catch (InterruptedException error) { Thread.currentThread().interrupt(); }
            byte[] bytes = body.getBytes(java.nio.charset.StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", contentType);
            exchange.sendResponseHeaders(status, bytes.length);
            try (var output = exchange.getResponseBody()) { output.write(bytes); }
        });
        server.start();
        baseUrl = "http://127.0.0.1:" + server.getAddress().getPort() + "/api/v1";
    }

    @AfterEach void stopServer() { if (server != null) server.stop(0); }

    @Test void platformCatalogIsAnExactAllowlistAndExposesDirectMethod() throws Exception {
        assertEquals(32, Client.OPERATION_IDS.size());
        assertEquals(List.of("serebii-abilitydex-ability", "serebii-abilitydex-ability-list", "serebii-attackdex-move", "serebii-attackdex-move-list", "serebii-itemdex-item", "serebii-itemdex-item-list", "serebii-news", "serebii-pokedex-pokemon", "serebii-pokedex-pokemon-list", "serebii-pokemongo-eggs", "serebii-pokemongo-event-categories", "serebii-pokemongo-event-detail-community-day", "serebii-pokemongo-event-detail-global", "serebii-pokemongo-event-detail-hatch-day", "serebii-pokemongo-event-detail-incense-day", "serebii-pokemongo-event-detail-max-battle-day", "serebii-pokemongo-event-detail-raid-day", "serebii-pokemongo-event-detail-real-life", "serebii-pokemongo-event-detail-research-day", "serebii-pokemongo-event-detail-ticket", "serebii-pokemongo-event-only-moves", "serebii-pokemongo-event-only-research", "serebii-pokemongo-events", "serebii-pokemongo-page", "serebii-pokemongo-pokemon", "serebii-pokemongo-pokemon-list", "serebii-pokemongo-raid-bosses", "serebii-pokemongo-spotlight-hours", "serebii-pokemongo-team-go-rocket", "serebii-pokemongo-unown-events", "serebii-scarletviolet-tera-raid-events", "serebii-serial-codes"), Client.OPERATION_IDS);
        assertEquals(new java.util.TreeSet<>(Client.OPERATION_IDS), new java.util.TreeSet<>(Client.operations().keySet()));
        assertEquals(Client.OPERATION_IDS.size(), new Client("key").getOperationCount());
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertThrows(IllegalArgumentException.class, () -> client.request("instagram-search", Map.of()));
            Object result = client.request("serebii-abilitydex-ability", Map.ofEntries(Map.entry("ability", "value &/one")));
            assertInstanceOf(Map.class, result);
            assertEquals("test-key", seenKey.get());
            assertTrue(seenUri.get().startsWith("/api/v1/"));
            assertTrue(seenUri.get().contains("%26"), "query values should be URL encoded");
            // This operation has no path parameters to encode.
        }
    }

    @Test void directMethodUsesTheSameOperationDispatch() throws Exception {
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            Object result = Client.class.getMethod("abilitydexAbility", Map.class).invoke(client, Map.ofEntries(Map.entry("ability", "value &/one")));
            assertInstanceOf(Map.class, result);
        }
    }

    @Test void returnsPlainTextWhenTheHostedResponseIsText() {
        contentType = "text/plain; charset=utf-8";
        body = "line one\nline two";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertEquals("line one\nline two", client.request("serebii-abilitydex-ability", Map.ofEntries(Map.entry("ability", "sample"))));
        }
    }

    @Test void surfacesHttpErrorsAndTimeouts() {
        status = 422;
        body = "{\"code\":422,\"msg\":\"bad input\"}";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            CrawloraException error = assertThrows(CrawloraException.class,
                    () -> client.request("serebii-abilitydex-ability", Map.ofEntries(Map.entry("ability", "value &/one"))));
            assertEquals(422, error.statusCode());
            assertTrue(error.getMessage().contains("bad input"));
        }
        status = 200;
        delayMillis = 250;
        try (Client client = new Client("test-key", baseUrl, Duration.ofMillis(20))) {
            assertThrows(CrawloraException.class, () -> client.request("serebii-abilitydex-ability", Map.ofEntries(Map.entry("ability", "value &/one"))));
        }
    }

    @Test void rejectsInvalidEnumsAndClosedClientCalls() {
        assertThrows(IllegalArgumentException.class, () -> new Client("key", baseUrl, Duration.ofSeconds(1)).request("serebii-attackdex-move", Map.ofEntries(Map.entry("edition", "__invalid_java_test_enum__"), Map.entry("move", "sample"))));
        Client client = new Client("key", baseUrl, Duration.ofSeconds(1));
        client.close();
        assertThrows(IllegalStateException.class, () -> client.request("serebii-abilitydex-ability", Map.ofEntries(Map.entry("ability", "value &/one"))));
    }
}
