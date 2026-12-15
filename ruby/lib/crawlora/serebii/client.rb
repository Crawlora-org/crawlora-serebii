require "json"
require "net/http"
require "uri"

module Crawlora
  module Serebii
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
      {"serebii-abilitydex-ability": {"bodyParam": null, "bodyRequired": false, "id": "serebii-abilitydex-ability", "method": "GET", "params": [{"description": "Ability id from serebii-abilitydex-ability-list, for example static", "in": "query", "name": "ability", "required": true, "type": "string", "x-example": "static"}], "path": "/serebii/abilitydex/ability", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "ability", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-abilitydex-ability-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-abilitydex-ability-list", "method": "GET", "params": [], "path": "/serebii/abilitydex/ability-list", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-attackdex-move": {"bodyParam": null, "bodyRequired": false, "id": "serebii-attackdex-move", "method": "GET", "params": [{"description": "AttackDex edition (generation)", "enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string", "x-example": "sv"}, {"description": "Move id from serebii-attackdex-move-list, for example thunderbolt", "in": "query", "name": "move", "required": true, "type": "string", "x-example": "thunderbolt"}], "path": "/serebii/attackdex/move", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string"}, {"in": "query", "name": "move", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-attackdex-move-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-attackdex-move-list", "method": "GET", "params": [{"description": "AttackDex edition (generation)", "enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string", "x-example": "sv"}], "path": "/serebii/attackdex/move-list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-itemdex-item": {"bodyParam": null, "bodyRequired": false, "id": "serebii-itemdex-item", "method": "GET", "params": [{"description": "Item id from serebii-itemdex-item-list, for example leftovers", "in": "query", "name": "item", "required": true, "type": "string", "x-example": "leftovers"}], "path": "/serebii/itemdex/item", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "item", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-itemdex-item-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-itemdex-item-list", "method": "GET", "params": [], "path": "/serebii/itemdex/item-list", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-news": {"bodyParam": null, "bodyRequired": false, "id": "serebii-news", "method": "GET", "params": [{"description": "Archive month as YYYY-MM, 2008-07 or later; cannot be combined with date", "in": "query", "name": "month", "type": "string"}, {"description": "Single day as YYYY-MM-DD; cannot be combined with month", "in": "query", "name": "date", "type": "string"}], "path": "/serebii/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "month", "type": "string"}, {"in": "query", "name": "date", "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokedex-pokemon": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokedex-pokemon", "method": "GET", "params": [{"description": "Pokédex edition", "enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string", "x-example": "sv"}, {"description": "Species id from serebii-pokedex-pokemon-list: 025 for rby-sm, pikachu for swsh, sv and champions", "in": "query", "name": "pokemon", "required": true, "type": "string", "x-example": "pikachu"}], "path": "/serebii/pokedex/pokemon", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string"}, {"in": "query", "name": "pokemon", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokedex-pokemon-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokedex-pokemon-list", "method": "GET", "params": [{"description": "Pokédex edition", "enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string", "x-example": "sv"}], "path": "/serebii/pokedex/pokemon-list", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["rby", "gs", "rs", "dp", "bw", "xy", "sm", "swsh", "sv", "champions"], "in": "query", "name": "edition", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-eggs": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-eggs", "method": "GET", "params": [], "path": "/serebii/pokemongo/eggs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-categories": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-categories", "method": "GET", "params": [], "path": "/serebii/pokemongo/event-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-community-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-community-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Community Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "november2026.shtml"}], "path": "/serebii/pokemongo/communityday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-global": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-global", "method": "GET", "params": [{"description": "Native event page filename returned by the Global Events list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "worldspaceweek.shtml"}], "path": "/serebii/pokemongo/events/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-hatch-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-hatch-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Hatch Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "sandileday.shtml"}], "path": "/serebii/pokemongo/hatchday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-incense-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-incense-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Incense Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "skorupiday.shtml"}], "path": "/serebii/pokemongo/incenseday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-max-battle-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-max-battle-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Max Battle Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "eternatusreturns.shtml"}], "path": "/serebii/pokemongo/maxbattleday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-raid-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-raid-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Raid Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "megachandelureday.shtml"}], "path": "/serebii/pokemongo/raidday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-real-life": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-real-life", "method": "GET", "params": [{"description": "Native event page filename returned by the Real Life Events list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "pokexcitingtaipei.shtml"}], "path": "/serebii/pokemongo/reallifeevents/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-research-day": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-research-day", "method": "GET", "params": [{"description": "Native event page filename returned by the Research Day list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "celestialday.shtml"}], "path": "/serebii/pokemongo/limitedresearchday/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-detail-ticket": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-detail-ticket", "method": "GET", "params": [{"description": "Native event page filename returned by the Ticket Events list", "in": "path", "name": "filename", "required": true, "type": "string", "x-example": "pokemongofest2023.shtml"}], "path": "/serebii/pokemongo/ticketevents/{filename}", "pathParams": ["filename"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-only-moves": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-only-moves", "method": "GET", "params": [], "path": "/serebii/pokemongo/event-only-moves", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-event-only-research": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-event-only-research", "method": "GET", "params": [], "path": "/serebii/pokemongo/event-only-research", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-events": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-events", "method": "GET", "params": [{"description": "Native event page filename from event-categories", "enum": ["events.shtml", "reallifeevents.shtml", "ticketevents.shtml", "communityday.shtml", "raidday.shtml", "maxbattleday.shtml", "incenseday.shtml", "limitedresearchday.shtml", "hatchday.shtml"], "in": "query", "name": "category", "required": true, "type": "string", "x-example": "events.shtml"}], "path": "/serebii/pokemongo/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["events.shtml", "reallifeevents.shtml", "ticketevents.shtml", "communityday.shtml", "raidday.shtml", "maxbattleday.shtml", "incenseday.shtml", "limitedresearchday.shtml", "hatchday.shtml"], "in": "query", "name": "category", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-page": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-page", "method": "GET", "params": [{"description": "Pokémon GO list page (the Serebii file name under /pokemongo/)", "enum": ["backgrounds", "buddy", "evolution", "exclusives", "fieldresearch", "gobattleleague", "items", "masterworkresearch", "maxbattles", "medals", "megaevolution", "moves", "seasons", "shadowpokemon", "shiny", "specialresearch", "stickers", "teamgorockettakeovers", "tms", "todaysviewresearch", "weather"], "in": "query", "name": "page", "required": true, "type": "string", "x-example": "shiny"}], "path": "/serebii/pokemongo/page", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["backgrounds", "buddy", "evolution", "exclusives", "fieldresearch", "gobattleleague", "items", "masterworkresearch", "maxbattles", "medals", "megaevolution", "moves", "seasons", "shadowpokemon", "shiny", "specialresearch", "stickers", "teamgorockettakeovers", "tms", "todaysviewresearch", "weather"], "in": "query", "name": "page", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-pokemon": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-pokemon", "method": "GET", "params": [{"description": "National Dex number from serebii-pokemongo-pokemon-list, for example 025 or 1000", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "025"}], "path": "/serebii/pokemongo/pokemon", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "number", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-pokemon-list": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-pokemon-list", "method": "GET", "params": [], "path": "/serebii/pokemongo/pokemon-list", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-raid-bosses": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-raid-bosses", "method": "GET", "params": [], "path": "/serebii/pokemongo/raid-bosses", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-spotlight-hours": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-spotlight-hours", "method": "GET", "params": [], "path": "/serebii/pokemongo/spotlight-hours", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-team-go-rocket": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-team-go-rocket", "method": "GET", "params": [], "path": "/serebii/pokemongo/team-go-rocket", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-pokemongo-unown-events": {"bodyParam": null, "bodyRequired": false, "id": "serebii-pokemongo-unown-events", "method": "GET", "params": [], "path": "/serebii/pokemongo/unown-events", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-scarletviolet-tera-raid-events": {"bodyParam": null, "bodyRequired": false, "id": "serebii-scarletviolet-tera-raid-events", "method": "GET", "params": [], "path": "/serebii/scarletviolet/tera-raid-events", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "serebii-serial-codes": {"bodyParam": null, "bodyRequired": false, "id": "serebii-serial-codes", "method": "GET", "params": [{"description": "Game section", "enum": ["scarletviolet", "legendsz-a", "pokemonchampions", "pokemonpokopia", "swordshield", "brilliantdiamondshiningpearl", "legendsarceus", "letsgopikachueevee", "ultrasunultramoon", "sunmoon", "xy"], "in": "query", "name": "game", "required": true, "type": "string", "x-example": "scarletviolet"}], "path": "/serebii/serial-codes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["scarletviolet", "legendsz-a", "pokemonchampions", "pokemonpokopia", "swordshield", "brilliantdiamondshiningpearl", "legendsarceus", "letsgopikachueevee", "ultrasunultramoon", "sunmoon", "xy"], "in": "query", "name": "game", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["serebii-abilitydex-ability", "serebii-abilitydex-ability-list", "serebii-attackdex-move", "serebii-attackdex-move-list", "serebii-itemdex-item", "serebii-itemdex-item-list", "serebii-news", "serebii-pokedex-pokemon", "serebii-pokedex-pokemon-list", "serebii-pokemongo-eggs", "serebii-pokemongo-event-categories", "serebii-pokemongo-event-detail-community-day", "serebii-pokemongo-event-detail-global", "serebii-pokemongo-event-detail-hatch-day", "serebii-pokemongo-event-detail-incense-day", "serebii-pokemongo-event-detail-max-battle-day", "serebii-pokemongo-event-detail-raid-day", "serebii-pokemongo-event-detail-real-life", "serebii-pokemongo-event-detail-research-day", "serebii-pokemongo-event-detail-ticket", "serebii-pokemongo-event-only-moves", "serebii-pokemongo-event-only-research", "serebii-pokemongo-events", "serebii-pokemongo-page", "serebii-pokemongo-pokemon", "serebii-pokemongo-pokemon-list", "serebii-pokemongo-raid-bosses", "serebii-pokemongo-spotlight-hours", "serebii-pokemongo-team-go-rocket", "serebii-pokemongo-unown-events", "serebii-scarletviolet-tera-raid-events", "serebii-serial-codes"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-serebii-ruby/0.1.0", transport: nil)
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

            define_method('abilitydex_ability') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-abilitydex-ability', params, response_type: response_type)
      end
      define_method('abilitydex_ability_list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-abilitydex-ability-list', params, response_type: response_type)
      end
      define_method('attackdex_move') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-attackdex-move', params, response_type: response_type)
      end
      define_method('attackdex_move_list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-attackdex-move-list', params, response_type: response_type)
      end
      define_method('itemdex_item') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-itemdex-item', params, response_type: response_type)
      end
      define_method('itemdex_item_list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-itemdex-item-list', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-news', params, response_type: response_type)
      end
      define_method('pokedex_pokemon') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokedex-pokemon', params, response_type: response_type)
      end
      define_method('pokedex_pokemon_list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokedex-pokemon-list', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_community_day') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-community-day', params, response_type: response_type)
      end
      define_method('pokemongo_eggs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-eggs', params, response_type: response_type)
      end
      define_method('pokemongo_event_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-categories', params, response_type: response_type)
      end
      define_method('pokemongo_event_only_moves') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-only-moves', params, response_type: response_type)
      end
      define_method('pokemongo_event_only_research') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-only-research', params, response_type: response_type)
      end
      define_method('pokemongo_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-events', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_global') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-global', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_hatch_day') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-hatch-day', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_incense_day') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-incense-day', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_research_day') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-research-day', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_max_battle_day') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-max-battle-day', params, response_type: response_type)
      end
      define_method('pokemongo_page') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-page', params, response_type: response_type)
      end
      define_method('pokemongo_pokemon') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-pokemon', params, response_type: response_type)
      end
      define_method('pokemongo_pokemon_list') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-pokemon-list', params, response_type: response_type)
      end
      define_method('pokemongo_raid_bosses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-raid-bosses', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_raid_day') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-raid-day', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_real_life') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-real-life', params, response_type: response_type)
      end
      define_method('pokemongo_spotlight_hours') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-spotlight-hours', params, response_type: response_type)
      end
      define_method('pokemongo_team_go_rocket') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-team-go-rocket', params, response_type: response_type)
      end
      define_method('pokemongo_event_detail_ticket') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-event-detail-ticket', params, response_type: response_type)
      end
      define_method('pokemongo_unown_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-pokemongo-unown-events', params, response_type: response_type)
      end
      define_method('scarletviolet_tera_raid_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-scarletviolet-tera-raid-events', params, response_type: response_type)
      end
      define_method('serial_codes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('serebii-serial-codes', params, response_type: response_type)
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
