require_relative "lib/crawlora/twitch/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-twitch"
  spec.version = Crawlora::Twitch::VERSION
  spec.summary = "Twitch API client for Crawlora (22 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Twitch API. Access channel profiles, categories, live streams, clips, videos, and schedules. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=twitch-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-twitch", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-twitch/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
