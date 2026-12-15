<?php

declare(strict_types=1);

namespace Crawlora\Twitch;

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

    public const PLATFORM = 'twitch';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 22;
    public const OPERATION_IDS = ["twitch-category-banner", "twitch-category-directory", "twitch-channel", "twitch-channel-about", "twitch-channel-badges", "twitch-channel-collaborators", "twitch-channel-drops", "twitch-channel-goals", "twitch-channel-guests", "twitch-channel-home-carousel", "twitch-channel-leaderboards", "twitch-channel-panels", "twitch-channel-shell", "twitch-channel-support-buttons", "twitch-clips", "twitch-schedule", "twitch-search", "twitch-streams", "twitch-team", "twitch-top-games", "twitch-videos", "twitch-vod-comments"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"twitch-category-banner": {"bodyParam": null, "bodyRequired": false, "id": "twitch-category-banner", "method": "GET", "params": [{"description": "Twitch category slug (the lowercase URL slug, e.g. just-chatting)", "in": "query", "name": "game", "required": true, "type": "string", "x-example": "just-chatting"}], "path": "/twitch/category-banner", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-category-directory": {"bodyParam": null, "bodyRequired": false, "id": "twitch-category-directory", "method": "GET", "params": [{"description": "Twitch category slug (the lowercase URL slug, e.g. just-chatting)", "in": "query", "name": "game", "required": true, "type": "string", "x-example": "just-chatting"}], "path": "/twitch/category-directory", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. caedrel for twitch.tv/caedrel)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "caedrel"}], "path": "/twitch/channel", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-about": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-about", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-about", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-badges": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-badges", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-badges", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-collaborators": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-collaborators", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-collaborators", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-drops": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-drops", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-drops", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-goals": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-goals", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-goals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-guests": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-guests", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-guests", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-home-carousel": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-home-carousel", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-home-carousel", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-leaderboards": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-leaderboards", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-leaderboards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-panels": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-panels", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-panels", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-shell": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-shell", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-shell", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-support-buttons": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-support-buttons", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-support-buttons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-clips": {"bodyParam": null, "bodyRequired": false, "id": "twitch-clips", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. caedrel for twitch.tv/caedrel)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "caedrel"}, {"description": "Number of clips to return (default 20, max 100)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Clip window: last_day, last_week (default), last_month or all_time", "enum": ["last_day", "last_week", "last_month", "all_time"], "in": "query", "name": "filter", "type": "string", "x-example": "last_week"}], "path": "/twitch/clips", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["last_day", "last_week", "last_month", "all_time"], "in": "query", "name": "filter", "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-schedule": {"bodyParam": null, "bodyRequired": false, "id": "twitch-schedule", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug)", "in": "query", "name": "channel", "required": true, "type": "string", "x-example": "caedrel"}, {"description": "Number of weeks ahead to return, starting today (default 1, max 4)", "in": "query", "name": "weeks", "type": "integer", "x-example": 1}], "path": "/twitch/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "channel", "required": true, "type": "string"}, {"in": "query", "name": "weeks", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-search": {"bodyParam": null, "bodyRequired": false, "id": "twitch-search", "method": "GET", "params": [{"description": "Search text (category/game name or channel name)", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "valorant"}, {"description": "Number of results to return (default 10, max 30)", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/twitch/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-streams": {"bodyParam": null, "bodyRequired": false, "id": "twitch-streams", "method": "GET", "params": [{"description": "Twitch game/category slug (the lowercase URL slug from twitch.tv/directory/category/{slug})", "in": "query", "name": "game", "required": true, "type": "string", "x-example": "league-of-legends"}, {"description": "Number of streams to return (default 20, max 100)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/twitch/streams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-team": {"bodyParam": null, "bodyRequired": false, "id": "twitch-team", "method": "GET", "params": [{"description": "Twitch team slug (the lowercase URL slug from twitch.tv/team/{slug})", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "yumetalent"}], "path": "/twitch/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-top-games": {"bodyParam": null, "bodyRequired": false, "id": "twitch-top-games", "method": "GET", "params": [{"description": "Number of games to return (default 20, max 100)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/twitch/top-games", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-videos": {"bodyParam": null, "bodyRequired": false, "id": "twitch-videos", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. lck for twitch.tv/lck)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "lck"}, {"description": "Number of videos to return (default 20, max 100)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/twitch/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-vod-comments": {"bodyParam": null, "bodyRequired": false, "id": "twitch-vod-comments", "method": "GET", "params": [{"description": "Twitch VOD/video id (the numeric id from twitch.tv/videos/{id})", "in": "query", "name": "video", "required": true, "type": "string", "x-example": "2845804307"}, {"description": "Start the page from this point in the VOD's timeline, in seconds (default 0)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/twitch/vod-comments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "video", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-twitch-php/0.1.0',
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

    public function category_banner(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-category-banner", $params, $responseType);
    }
    public function category_directory(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-category-directory", $params, $responseType);
    }
    public function channel(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel", $params, $responseType);
    }
    public function channel_about(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-about", $params, $responseType);
    }
    public function channel_badges(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-badges", $params, $responseType);
    }
    public function channel_collaborators(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-collaborators", $params, $responseType);
    }
    public function channel_drops(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-drops", $params, $responseType);
    }
    public function channel_goals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-goals", $params, $responseType);
    }
    public function channel_guests(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-guests", $params, $responseType);
    }
    public function channel_home_carousel(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-home-carousel", $params, $responseType);
    }
    public function channel_leaderboards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-leaderboards", $params, $responseType);
    }
    public function channel_panels(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-panels", $params, $responseType);
    }
    public function channel_shell(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-shell", $params, $responseType);
    }
    public function channel_support_buttons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-channel-support-buttons", $params, $responseType);
    }
    public function clips(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-clips", $params, $responseType);
    }
    public function schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-schedule", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-search", $params, $responseType);
    }
    public function streams(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-streams", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-team", $params, $responseType);
    }
    public function top_games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-top-games", $params, $responseType);
    }
    public function videos(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-videos", $params, $responseType);
    }
    public function vod_comments(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("twitch-vod-comments", $params, $responseType);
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
