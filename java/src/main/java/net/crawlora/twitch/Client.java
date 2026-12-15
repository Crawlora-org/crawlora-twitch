package net.crawlora.twitch;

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

/** Client for the Twitch endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 22;
    public static final List<String> OPERATION_IDS = List.of(
            "twitch-category-banner",
            "twitch-category-directory",
            "twitch-channel",
            "twitch-channel-about",
            "twitch-channel-badges",
            "twitch-channel-collaborators",
            "twitch-channel-drops",
            "twitch-channel-goals",
            "twitch-channel-guests",
            "twitch-channel-home-carousel",
            "twitch-channel-leaderboards",
            "twitch-channel-panels",
            "twitch-channel-shell",
            "twitch-channel-support-buttons",
            "twitch-clips",
            "twitch-schedule",
            "twitch-search",
            "twitch-streams",
            "twitch-team",
            "twitch-top-games",
            "twitch-videos",
            "twitch-vod-comments"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("twitch-category-banner", new Operation("twitch-category-banner", "GET", "/twitch/category-banner", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-category-directory", new Operation("twitch-category-directory", "GET", "/twitch/category-directory", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel", new Operation("twitch-channel", "GET", "/twitch/channel", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-about", new Operation("twitch-channel-about", "GET", "/twitch/channel-about", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-badges", new Operation("twitch-channel-badges", "GET", "/twitch/channel-badges", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-collaborators", new Operation("twitch-channel-collaborators", "GET", "/twitch/channel-collaborators", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-drops", new Operation("twitch-channel-drops", "GET", "/twitch/channel-drops", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-goals", new Operation("twitch-channel-goals", "GET", "/twitch/channel-goals", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-guests", new Operation("twitch-channel-guests", "GET", "/twitch/channel-guests", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-home-carousel", new Operation("twitch-channel-home-carousel", "GET", "/twitch/channel-home-carousel", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-leaderboards", new Operation("twitch-channel-leaderboards", "GET", "/twitch/channel-leaderboards", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-panels", new Operation("twitch-channel-panels", "GET", "/twitch/channel-panels", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-shell", new Operation("twitch-channel-shell", "GET", "/twitch/channel-shell", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-channel-support-buttons", new Operation("twitch-channel-support-buttons", "GET", "/twitch/channel-support-buttons", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-clips", new Operation("twitch-clips", "GET", "/twitch/clips", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("filter", new Param("filter", "query", false, "string", List.of("last_day", "last_week", "last_month", "all_time"), "csv"))), List.of("application/json")));
        operations.put("twitch-schedule", new Operation("twitch-schedule", "GET", "/twitch/schedule", Map.ofEntries(Map.entry("channel", new Param("channel", "query", true, "string", List.of(), "csv")), Map.entry("weeks", new Param("weeks", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-search", new Operation("twitch-search", "GET", "/twitch/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-streams", new Operation("twitch-streams", "GET", "/twitch/streams", Map.ofEntries(Map.entry("game", new Param("game", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-team", new Operation("twitch-team", "GET", "/twitch/team", Map.ofEntries(Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-top-games", new Operation("twitch-top-games", "GET", "/twitch/top-games", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-videos", new Operation("twitch-videos", "GET", "/twitch/videos", Map.ofEntries(Map.entry("login", new Param("login", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("twitch-vod-comments", new Operation("twitch-vod-comments", "GET", "/twitch/vod-comments", Map.ofEntries(Map.entry("video", new Param("video", "query", true, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown Twitch operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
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
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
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

    public Object categoryBanner(Map<String, ?> params) { return request("twitch-category-banner", params); }
    public Object categoryDirectory(Map<String, ?> params) { return request("twitch-category-directory", params); }
    public Object channel(Map<String, ?> params) { return request("twitch-channel", params); }
    public Object channelAbout(Map<String, ?> params) { return request("twitch-channel-about", params); }
    public Object channelBadges(Map<String, ?> params) { return request("twitch-channel-badges", params); }
    public Object channelCollaborators(Map<String, ?> params) { return request("twitch-channel-collaborators", params); }
    public Object channelDrops(Map<String, ?> params) { return request("twitch-channel-drops", params); }
    public Object channelGoals(Map<String, ?> params) { return request("twitch-channel-goals", params); }
    public Object channelGuests(Map<String, ?> params) { return request("twitch-channel-guests", params); }
    public Object channelHomeCarousel(Map<String, ?> params) { return request("twitch-channel-home-carousel", params); }
    public Object channelLeaderboards(Map<String, ?> params) { return request("twitch-channel-leaderboards", params); }
    public Object channelPanels(Map<String, ?> params) { return request("twitch-channel-panels", params); }
    public Object channelShell(Map<String, ?> params) { return request("twitch-channel-shell", params); }
    public Object channelSupportButtons(Map<String, ?> params) { return request("twitch-channel-support-buttons", params); }
    public Object clips(Map<String, ?> params) { return request("twitch-clips", params); }
    public Object schedule(Map<String, ?> params) { return request("twitch-schedule", params); }
    public Object search(Map<String, ?> params) { return request("twitch-search", params); }
    public Object streams(Map<String, ?> params) { return request("twitch-streams", params); }
    public Object team(Map<String, ?> params) { return request("twitch-team", params); }
    public Object topGames(Map<String, ?> params) { return request("twitch-top-games", params); }
    public Object videos(Map<String, ?> params) { return request("twitch-videos", params); }
    public Object vodComments(Map<String, ?> params) { return request("twitch-vod-comments", params); }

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
