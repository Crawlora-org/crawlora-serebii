require_relative "lib/crawlora/serebii/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-serebii"
  spec.version = Crawlora::Serebii::VERSION
  spec.summary = "Serebii API client for Crawlora (32 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Serebii API. Access Pokédex entries, moves, abilities, items, and Pokémon GO events and guides. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=serebii-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-serebii", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-serebii/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
