require "json"
require "net/http"
require "uri"

module Crawlora
  module Twitch
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"twitch-category-banner": {"bodyParam": null, "bodyRequired": false, "id": "twitch-category-banner", "method": "GET", "params": [{"description": "Twitch category slug (the lowercase URL slug, e.g. just-chatting)", "in": "query", "name": "game", "required": true, "type": "string", "x-example": "just-chatting"}], "path": "/twitch/category-banner", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-category-directory": {"bodyParam": null, "bodyRequired": false, "id": "twitch-category-directory", "method": "GET", "params": [{"description": "Twitch category slug (the lowercase URL slug, e.g. just-chatting)", "in": "query", "name": "game", "required": true, "type": "string", "x-example": "just-chatting"}], "path": "/twitch/category-directory", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. caedrel for twitch.tv/caedrel)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "caedrel"}], "path": "/twitch/channel", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-about": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-about", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-about", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-badges": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-badges", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-badges", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-collaborators": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-collaborators", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-collaborators", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-drops": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-drops", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-drops", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-goals": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-goals", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-goals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-guests": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-guests", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-guests", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-home-carousel": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-home-carousel", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-home-carousel", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-leaderboards": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-leaderboards", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-leaderboards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-panels": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-panels", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-panels", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-shell": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-shell", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-shell", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-channel-support-buttons": {"bodyParam": null, "bodyRequired": false, "id": "twitch-channel-support-buttons", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. xqc for twitch.tv/xqc)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "xqc"}], "path": "/twitch/channel-support-buttons", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-clips": {"bodyParam": null, "bodyRequired": false, "id": "twitch-clips", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. caedrel for twitch.tv/caedrel)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "caedrel"}, {"description": "Number of clips to return (default 20, max 100)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Clip window: last_day, last_week (default), last_month or all_time", "enum": ["last_day", "last_week", "last_month", "all_time"], "in": "query", "name": "filter", "type": "string", "x-example": "last_week"}], "path": "/twitch/clips", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["last_day", "last_week", "last_month", "all_time"], "in": "query", "name": "filter", "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-schedule": {"bodyParam": null, "bodyRequired": false, "id": "twitch-schedule", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug)", "in": "query", "name": "channel", "required": true, "type": "string", "x-example": "caedrel"}, {"description": "Number of weeks ahead to return, starting today (default 1, max 4)", "in": "query", "name": "weeks", "type": "integer", "x-example": 1}], "path": "/twitch/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "channel", "required": true, "type": "string"}, {"in": "query", "name": "weeks", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-search": {"bodyParam": null, "bodyRequired": false, "id": "twitch-search", "method": "GET", "params": [{"description": "Search text (category/game name or channel name)", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "valorant"}, {"description": "Number of results to return (default 10, max 30)", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/twitch/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-streams": {"bodyParam": null, "bodyRequired": false, "id": "twitch-streams", "method": "GET", "params": [{"description": "Twitch game/category slug (the lowercase URL slug from twitch.tv/directory/category/{slug})", "in": "query", "name": "game", "required": true, "type": "string", "x-example": "league-of-legends"}, {"description": "Number of streams to return (default 20, max 100)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/twitch/streams", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-team": {"bodyParam": null, "bodyRequired": false, "id": "twitch-team", "method": "GET", "params": [{"description": "Twitch team slug (the lowercase URL slug from twitch.tv/team/{slug})", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "yumetalent"}], "path": "/twitch/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "twitch-top-games": {"bodyParam": null, "bodyRequired": false, "id": "twitch-top-games", "method": "GET", "params": [{"description": "Number of games to return (default 20, max 100)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/twitch/top-games", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-videos": {"bodyParam": null, "bodyRequired": false, "id": "twitch-videos", "method": "GET", "params": [{"description": "Twitch channel login (the lowercase URL slug, e.g. lck for twitch.tv/lck)", "in": "query", "name": "login", "required": true, "type": "string", "x-example": "lck"}, {"description": "Number of videos to return (default 20, max 100)", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/twitch/videos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "login", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "twitch-vod-comments": {"bodyParam": null, "bodyRequired": false, "id": "twitch-vod-comments", "method": "GET", "params": [{"description": "Twitch VOD/video id (the numeric id from twitch.tv/videos/{id})", "in": "query", "name": "video", "required": true, "type": "string", "x-example": "2845804307"}, {"description": "Start the page from this point in the VOD's timeline, in seconds (default 0)", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/twitch/vod-comments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "video", "required": true, "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["twitch-category-banner", "twitch-category-directory", "twitch-channel", "twitch-channel-about", "twitch-channel-badges", "twitch-channel-collaborators", "twitch-channel-drops", "twitch-channel-goals", "twitch-channel-guests", "twitch-channel-home-carousel", "twitch-channel-leaderboards", "twitch-channel-panels", "twitch-channel-shell", "twitch-channel-support-buttons", "twitch-clips", "twitch-schedule", "twitch-search", "twitch-streams", "twitch-team", "twitch-top-games", "twitch-videos", "twitch-vod-comments"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-twitch-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('category_banner') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-category-banner', params, response_type: response_type)
      end
      define_method('category_directory') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-category-directory', params, response_type: response_type)
      end
      define_method('channel') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel', params, response_type: response_type)
      end
      define_method('channel_about') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-about', params, response_type: response_type)
      end
      define_method('channel_badges') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-badges', params, response_type: response_type)
      end
      define_method('channel_collaborators') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-collaborators', params, response_type: response_type)
      end
      define_method('channel_drops') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-drops', params, response_type: response_type)
      end
      define_method('channel_goals') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-goals', params, response_type: response_type)
      end
      define_method('channel_guests') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-guests', params, response_type: response_type)
      end
      define_method('channel_home_carousel') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-home-carousel', params, response_type: response_type)
      end
      define_method('channel_leaderboards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-leaderboards', params, response_type: response_type)
      end
      define_method('channel_panels') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-panels', params, response_type: response_type)
      end
      define_method('channel_shell') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-shell', params, response_type: response_type)
      end
      define_method('channel_support_buttons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-channel-support-buttons', params, response_type: response_type)
      end
      define_method('clips') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-clips', params, response_type: response_type)
      end
      define_method('schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-schedule', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-search', params, response_type: response_type)
      end
      define_method('streams') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-streams', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-team', params, response_type: response_type)
      end
      define_method('top_games') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-top-games', params, response_type: response_type)
      end
      define_method('videos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-videos', params, response_type: response_type)
      end
      define_method('vod_comments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('twitch-vod-comments', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
